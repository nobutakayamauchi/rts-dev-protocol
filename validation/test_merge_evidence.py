"""Local sandbox and detached decision controls; no merge, signing service or AI run."""
import copy
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

ROOT = Path(__file__).resolve().parents[1]
READER = ROOT / "validation/recover_fixture.cjs"
DOMAIN = b"kernel-document-review-control-v1\n"


def canonical(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def attached_evidence(expected, envelope, endorsement, trusted_key, evidence_bytes, now):
    """Synthetic detached signature verification; trusted key comes from outside candidate.

    No production trust-store, clock, Git or side-effect integration. Returns a review
    candidate only, not permission.
    """
    try:
        if not isinstance(expected, dict) or envelope != expected:
            return "BLOCKED"
        if set(envelope) != {"repository", "base", "candidate", "tree", "decision_id",
                             "decision_kind", "scope", "evidence_sha256", "approver",
                             "issued", "expires", "known_unknowns", "rollback", "decision"}:
            return "BLOCKED"
        if (envelope["decision_kind"] != "DOCUMENT_MERGE"
                or envelope["decision"] != "APPROVE_WITH_LIMITS"
                or envelope["scope"] != "proposal documentation and local test fixtures only"
                or envelope["rollback"] != envelope["base"]
                or type(now) is not int or type(envelope["issued"]) is not int
                or type(envelope["expires"]) is not int
                or not envelope["issued"] <= now < envelope["expires"]
                or not isinstance(evidence_bytes, bytes)
                or sha_bytes(evidence_bytes) != envelope["evidence_sha256"]):
            return "BLOCKED"
        trusted_key.verify(endorsement, DOMAIN + canonical(envelope))
        return "REVIEW_REQUIRED"
    except (InvalidSignature, TypeError, ValueError, KeyError, AttributeError):
        return "BLOCKED"


class DetachedEvidenceTests(unittest.TestCase):
    def test_signature_evidence_and_scope_are_bound(self):
        # Ephemeral TEST keys, discarded after execution. Never real authority.
        key = Ed25519PrivateKey.generate()
        impostor = Ed25519PrivateKey.generate()
        packet = canonical({"checks": ["synthetic-control"], "unknown": ["actual model"]})
        expected = dict(repository="example/local-test", base="1"*40, candidate="2"*40,
                        tree="3"*40, decision_id="synthetic-only", decision_kind="DOCUMENT_MERGE",
                        scope="proposal documentation and local test fixtures only",
                        evidence_sha256=sha_bytes(packet), approver="synthetic", issued=100,
                        expires=200, known_unknowns=["real model"], rollback="1"*40,
                        decision="APPROVE_WITH_LIMITS")
        signature = key.sign(DOMAIN + canonical(expected))
        def verify(record=expected, sig=signature, public=key.public_key(), data=packet, now=150):
            return attached_evidence(expected, record, sig, public, data, now)

        self.assertEqual(verify(), "REVIEW_REQUIRED")
        for field, value in (
            ("candidate", "4"*40), ("base", "4"*40), ("tree", "4"*40),
            ("decision_kind", "ROLE_APPROVAL"), ("scope", "all repos"),
            ("rollback", "4"*40), ("known_unknowns", []),
            ("decision", "REJECT"), ("approver", "substituted"),
        ):
            with self.subTest(field=field):
                changed = dict(expected, **{field: value})
                self.assertEqual(verify(record=changed), "BLOCKED")
                # Even a properly signed but differently scoped record cannot match this reference.
                self.assertEqual(verify(record=changed, sig=key.sign(DOMAIN + canonical(changed))),
                                 "BLOCKED")
                self.assertEqual(verify(), "REVIEW_REQUIRED")
        for label, kwargs in (
            ("changed evidence bytes", {"data": packet+b" "}),
            ("substituted signer", {"sig": impostor.sign(DOMAIN + canonical(expected))}),
            ("wrong externally trusted key", {"public": impostor.public_key()}),
            ("expired", {"now": 200}), ("not yet valid", {"now": 99}),
            ("invalid signature", {"sig": b"x"*64}),
        ):
            with self.subTest(label=label):
                self.assertEqual(verify(**kwargs), "BLOCKED")
                self.assertEqual(verify(), "REVIEW_REQUIRED")


class LocalRecoveryTests(unittest.TestCase):
    def test_independent_runtime_recovers_readset_after_interruption(self):
        node = shutil.which("node")
        self.assertIsNotNone(node, "Node.js required for the separate-runtime control")
        # Python writer and JS reader are separate implementations, not two AI models.
        # Only synthetic data is passed; no credential or source repository files.
        with tempfile.TemporaryDirectory(prefix="kernel-sandbox-") as folder:
            root = Path(folder)
            incumbent = root / "incumbent"
            fresh = root / "replacement"
            incumbent.mkdir()
            fresh.mkdir()
            state = dict(completed=False, items=["watercolor", "cel", "watercolor"],
                         job="hikari-control", unknown=["watch"])
            expected_state = canonical(state)
            expected_pin = sha_bytes(expected_state)
            env = {"PATH": os.defpath, "LANG": "C", "HOME": str(root)}
            writer = subprocess.run(
                [sys.executable, "-IB", "-c",
                 "import os,sys; from pathlib import Path; "
                 "Path('state.json').write_bytes(sys.stdin.buffer.read()); os._exit(42)"],
                input=expected_state, capture_output=True, cwd=incumbent, env=env, timeout=10)
            self.assertEqual(writer.returncode, 42)
            self.assertEqual(sorted(x.name for x in incumbent.iterdir()), ["state.json"])
            observed = (incumbent / "state.json").read_bytes()
            self.assertEqual(sha_bytes(observed), expected_pin)
            dest = fresh / "state.json"
            dest.write_bytes(observed)
            expected_result = canonical(dict(authority="NONE", items=["cel", "watercolor"],
                                             status="REVIEW_REQUIRED", unknown=["watch"])) + b"\n"
            def recovered(pin=expected_pin):
                before = {p.name: p.read_bytes() for p in fresh.iterdir()}
                result = subprocess.run([node, str(READER), pin], cwd=fresh, env=env,
                                        capture_output=True, timeout=10)
                after = {p.name: p.read_bytes() for p in fresh.iterdir()}
                self.assertEqual(before, after, "replacement must not write inputs")
                return result
            for label, bad, pin in (
                ("tampered bytes", canonical(dict(state, unknown=[])), expected_pin),
                ("wrong pin", observed, "0"*64),
                ("rehashed missing unknown", canonical(dict(state, unknown=[])),
                 sha_bytes(canonical(dict(state, unknown=[])))),
                ("duplicate keys", b'{"completed":true,'+observed[1:],
                 sha_bytes(b'{"completed":true,'+observed[1:])),
                ("completed job replay", canonical(dict(state, completed=True)),
                 sha_bytes(canonical(dict(state, completed=True)))),
            ):
                with self.subTest(label=label):
                    dest.write_bytes(bad)
                    bad_result = recovered(pin)
                    self.assertEqual((bad_result.returncode, bad_result.stdout), (9, b""))
                    dest.write_bytes(observed)
                    good = recovered()
                    self.assertEqual((good.returncode, good.stdout), (0, expected_result))
            dest.unlink()
            result = subprocess.run([node, str(READER), expected_pin], cwd=fresh, env=env,
                                    capture_output=True, timeout=10)
            self.assertEqual((result.returncode, result.stdout), (9, b""))
            dest.write_bytes(observed)
            self.assertEqual(recovered().stdout, expected_result)


if __name__ == "__main__":
    unittest.main()

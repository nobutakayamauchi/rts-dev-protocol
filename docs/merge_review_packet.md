# Kernel proposal-document merge review

This procedure prepares an exact-candidate review packet. It is not an
approval, new authority, production trust store, execution service or
authorization to adopt the Kernel.

## Separate decisions

| Decision | Required evidence and boundary |
|---|---|
| Local synthetic validation | Explicit task scope, disposable local folder, fixed read set, no real data, bounded execution, cleanup; do not change another repository. |
| Proposal-document merge | Human contract review of the exact candidate and base, independent code review, test and scope evidence, explicit human merge decision. No self-approval or unattended merge. |
| Actual adapter/model role | Real observed compatibility evidence, independently authenticated role decision and appropriate class controls. Local controls prove neither eligibility nor real model compatibility. |
| Non-core repository pilot / subsequent rollout | Separate local-repository permission, fixed candidate and scope, rollback and human decision; never reuse the old disputed fixture without resolving the objection. |
| RTS adoption | Separate RTS Stage 2 and Gate A/B requirements; blocked. |

A documentation merge records the proposal as a reference, not activation.
The distinction does not waive any existing human decision or pilot-scope
requirement. The local synthetic validation target is a disposable local
directory, not the old pilot repository. A real model role or other-repository
pilot remains unapproved.

## Exact candidate, evidence and authority

Before preparing an approval, read the current remote base and PR head,
compare the diff and inspect the resulting tree. Freeze the following in a
detached review packet (outside the candidate tree, to avoid circular hashes).
Use the operator-held evidence, not self-reported candidate metadata:

- repository, PR number, full base SHA, full head SHA and candidate tree SHA;
- exact changed-file roster and hashes of the frozen PROJECT, STATE and TESTS
  inputs (for a documentation proposal use the reviewed template bytes,
  label them as templates, and do not claim they are completed contracts);
- SHA-256 of the evidence report and artifact manifest, commands, observed
  results, tool/runtime versions, known unknowns and rollback reference;
- independent review link and commit SHA; stop if findings are unresolved;
- the human approval record specified by the [Human Authority Contract](contracts/HUMAN_AUTHORITY_CONTRACT_V1.md),
  referencing that exact packet.

Present the packet to the actual decision holder and record the explicit
decision through the authorized identity channel. Do not fill a synthetic
approval or sign on their behalf. A binding to review evidence is not proof
of identity or proof of human inspection. If a detached signature is used,
verify it with the independently trusted key and signed exact bytes; check
current status, expiry and revocations according to the locally adopted
authority policy. A signature from a key supplied by the candidate cannot
substitute for trusted identity. Recheck both refs, review status, test
evidence, local restrictions and the decision before any human-directed
merge. If base, head, scope, evidence or approval changes, stop and present
the new packet. Human review and merge authorization must remain distinct
from an execution permit. Never turn test controls into operational approval.

The human decision remains outside the candidate so changing a commit to
insert its own approval cannot silently invalidate the reference. Where
GitHub is the chosen review record, attach a link to the human decision and
exact candidate; the actual decision must come from the human, not an agent
claiming to be the human. No key, private approval material or customer data
belongs in the repository. If a required trusted identity channel or signer
is unavailable, keep the proposal on hold.

## Additional local evidence

Run the suite with Python 3, PyYAML, cryptography and Node.js installed; see
[validation instructions](kernel_validation.md). The added tests use ephemeral
Ed25519 test keys and the cryptography verifier, with no actual human key or
signature. They exercise binding of candidate, base, tree, scope, evidence
bytes, identity, validity interval and rollback. Corrected controls return
only REVIEW_REQUIRED. They do not grant a merge or replace the existing
ai-foundation signed execution permit.

A Python writer is stopped with exit 42 after persisting a pinned synthetic
state; a fresh Node.js reader (separate implementation) receives the declared
state file and independently held digest. It reconstructs the fixed roster
and preserves the unknown watch entry with authority NONE. It rejects
tampering, wrong input pins, missing state, duplicate keys, removed unknowns
and a completed-job replay. The reader is read-only in the tested directory;
only fixture bytes are passed to it. No OS-level adversarial isolation claim
or independent AI/model observation follows from this test. The folder is
temporary and no other repository is changed. No external action, privileged
operation or model API call is performed.

Local verification: Python 3.12.16, Node.js 24.24.0, PyYAML 6.0.3,
cryptography 50.0.0. Nine unittest methods pass including all negative and
restored controls. The exact execution result for a candidate must be
recorded outside the tree when its commit is known.

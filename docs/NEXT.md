# rts-dev-protocol Next Actions

Use the [existing inventory of 47 public procedures](inventory/public_procedures.md) for the next risk review. Revisit changed evidence and unresolved decisions only. Keep implementation and adoption decisions separate.

## Next Tasks

1. Check for new or changed procedures, prompts, checklists, and protocol notes.
2. Identify which materials are ready, draft, stale, duplicate, risky, or misplaced.
3. Confirm which procedures apply globally and which are repository-specific.
4. Separate facts, assumptions, unverified material, risks, and open questions.
5. Convert useful patterns into implementation-neutral development protocols.
6. Check local documentation links.
7. Decide which development protocol materials should remain here and which belong in adjacent repositories.

## Suggested Follow-up Files

The [PR review checklist](checklists/pr_review_checklist.md) is available for review. Try it on one change before deciding whether to adopt it. The remaining candidates are listed below.

```text
docs/contracts/implementation_contract.md
docs/relations/adjacent_repo_boundaries.md
```

## Inventory Categories

Use these labels during the next pass:

- READY: usable as reusable development protocol
- DRAFT: useful but incomplete
- STALE: likely outdated or superseded
- DUPLICATE: overlaps another protocol or checklist
- RISKY: could change runtime, product, deployment, or business behavior if followed blindly
- MOVE: belongs in another repository
- ARCHIVE: preserve for history only

## Development Protocol Review Checklist

Each development protocol item should explicitly describe:

- name
- path
- purpose
- applicable repositories
- required inputs
- allowed outputs
- prohibited actions
- review requirement
- rollback note
- next smallest safe action

If a protocol implies direct deployment, live mutation, customer contact, secret handling, or broad repository changes, mark it as `RISKY` and do not expand it until reviewed.

## Do Not Do Yet

Do not:

- add product implementation code
- add runtime execution code
- add deployment automation
- add secrets, API keys, or credentials
- import canonical RTS records
- rewrite all development procedures at once
- promote a protocol to mandatory ecosystem-wide status without review

## Next Recommended Task

Review K10 against the [proposed pre-execution procedure](security_cost_approval_protocol.md). Record any decision to adopt it separately for each affected repository.

For additions to the public inventory, keep these fields:

1. name
2. path
3. purpose
4. status label
5. applicable repo or repo class
6. required inputs
7. allowed outputs
8. risk
9. next smallest safe action

## Kernel draft review

The [Kernel inventory](inventory/dev_protocol_inventory.md) tracks draft artifacts separately. Review the contracts and the existing trial evidence before any new pilot. A repository receiving a trial must permit it under its own rules.

### What the recovery evidence covers

A separate offline session used only the [interruption state](https://github.com/nobutakayamauchi/codex-connector-test/blob/5108767adb4d2a2257750534a309ce09af47950f/.rts-dev/STATE.yaml) and the other four files in its recovery read set. The normalized output was 26 bytes including the final LF. Its SHA-256 matched the [recorded output](https://github.com/nobutakayamauchi/codex-connector-test/blob/d6b200b9e2da912cbc47cbf38b87e4106bf7cf1f/.rts-dev/EVIDENCE.yaml#L18-L25).

- Output SHA-256 `08baaf01a0dbf86bf577117349a9299fff18b195a8aebdbb3565149209085381`
- Exact output, no blank lines, uniqueness and byte ordering passed in the replay.
- This tested the old fixture in isolation. It did not test a different model, permissions on a live branch, rollback, human approval or the revised suite. No current test receives a pass from this exercise.

### Repeatable contract checks

The [local validation guide](kernel_validation.md) records synthetic C01–C10
counterexamples and corrected controls, a forced process restart and HIKARI
replays using pinned existing implementations. These tests check the design,
not the eligibility of any real AI. No template status is promoted.

### Before leaving Draft

Prepare the [exact-candidate review packet](merge_review_packet.md). The
documentary merge is distinct from actual adoption. Record the human contract
review and merge decision only after fixing the candidate and base. A local
synthetic validation may use an explicitly permitted disposable directory;
it cannot approve a different repository, role, live run or rollout.

1. Review the [authority contract](contracts/HUMAN_AUTHORITY_CONTRACT_V1.md), class inheritance, evidence fields, links, rollback and all YAML mappings at the candidate commit. Record the human review separately.
2. Resolve the [trial scope objection](https://github.com/nobutakayamauchi/codex-connector-test/pull/3#discussion_r3709814592) before reusing that repository. A different permitted, non-core sandbox may be proposed instead. Do not import the Kernel into another repository on the strength of the old pilot.
3. Verify the [model policy](policies/MODEL_MIGRATION_POLICY_V1.yaml) against the [test template](../templates/TESTS.template.yaml). Use fresh synthetic evidence and record adapter identity, versions, scope, limits, results and unknowns. Keep unrun tests marked `NOT_RUN`.
4. Keep the PR in Draft pending human contract review and the decision on a permitted pilot. A release, pilot, role assignment, merge and each rollout decision require distinct scope and evidence.

### Before expanding beyond a sandbox

After authorization, run a bounded interruption test under the pinned candidate contracts. A genuinely different model or execution agent must recover from the declared files. Record the exact version, compare output, scope, evidence quality, usage and rollback, and stop for a human decision. Preserve the distinction between a change of tools and a change of model.

### Proposed rollout order

```text
SANDBOX
→ COMPONENT
→ PRODUCT
→ RUNTIME
→ GOVERNANCE
→ TRUST_CORE
```

Each repository receives its own branch, evidence, rollback point, and human decision. No automatic cross-repository synchronization or mutation is permitted.

### RTS remains blocked

The [TRUST_CORE proposal](contracts/RTS_TRUST_CORE_ADAPTER_DRAFT_V1.md) requires merged Stage 2 classification, a reference and overlap review, a fixed RTS base and a bounded rollback. Gate A permits only an isolated proposal and read-only, fail-closed tests. Gate B requires separate RTS review of the diff, evidence, protected bytes, uncertainty and rollback. Do not change RTS, deploy, synchronize repositories or expand authority from this draft.

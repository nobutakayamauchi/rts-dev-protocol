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

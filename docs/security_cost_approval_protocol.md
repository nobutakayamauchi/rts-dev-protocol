# Security → Cost → Approval Development Protocol

**Proposal under review · K10 · RISKY**

This document grants no authority. A repository owner must explicitly review and adopt a defined scope before the following requirements take effect there. Existing local restrictions continue to apply. No Development Kernel installation is required.

Within that scope, use the procedure when development work can ingest untrusted content, invoke paid services, mutate external systems, publish material, or execute consequential actions. Reading trusted local material without such effects falls outside this proposal. Stop for review when scope is unclear.

## Required order

```text
1. Inspect and constrain input
2. Bind SECURITY_PASS to the exact inspected input hash
3. Estimate cost and operational consequence
4. Display the bounded execution envelope
5. Obtain explicit single-use approval
6. Consume the approval once and dispatch at most once within the envelope
7. Verify output and record the outcome
```

Skipping or reordering the gates is a protocol failure.

## Security inspection

Inspect relevant media, documents, archives, structured data, filenames, paths, metadata, manifests, prompts, URLs, environment references and command arguments. Keep inspection isolated and bounded. Quarantine anything that cannot be inspected safely without launching the proposed action.

Apply the following controls where relevant to the input.

- allowlisted formats and schemas
- actual MIME/structure verification
- size, duration, resolution, stream, recursion, and decompression limits
- path normalization and internally generated names
- no shell interpolation of untrusted values
- prompts and manifests treated as untrusted data
- active content and unnecessary metadata removed
- decoders/probes isolated, least-privileged, network-restricted, and timeout-bounded
- accepted media re-encoded into a constrained representation where practical
- ambiguous or uninspectable content quarantined or rejected
- downstream approval bound to the inspected content hash

If inspection transforms an input, retain the source hash and validate the final bytes separately. Bind the pass and approval to the exact bytes used for execution. Reject missing or mismatched hashes before estimation and recheck before dispatch.

## Cost and consequence estimate

After SECURITY_PASS, show the proposed limits and effects.

- provider, account/project, region, and operation
- resource size, model/API, CPU, memory, accelerator, runtime, parallelism, and retries
- input/output transfer and retention assumptions
- maximum monetary estimate or a reason execution must stop
- external side effects, publication, or mutation
- cancellation, rollback, and cleanup behavior

Limit execution to one task with bounded runtime and input, no automatic retry and no paid automatic fallback. Stop if an upper bound on cost or impact cannot be established. Record a zero cost explicitly for unpaid operations.

## Approval

An authorized human approves one specific execution. Review of a design, a PR merge, a project decision, passing tests or a previous run cannot authorize it. A project decision ID may link the records but cannot substitute for the execution approval.

Record a unique approval ID, approver, issue and expiration times, security result, input hash, exact command and parameters, provider, account, region, limits, expected effects, cleanup and rollback plan. For an entirely local operation, mark provider, account and region as inapplicable where appropriate. Always include the approver, expiration, input hash and execution bounds. Reference credentials by safe identifiers only. A change to any bound value invalidates the approval. Repeat inspection and estimation as needed and obtain a fresh decision.

Reject missing, expired, revoked, already consumed or mismatched approvals. Check and consume the approval atomically before dispatch. If dispatch status is uncertain, reconcile the original job before considering a new request. Never automatically resubmit. Publication and external writes each require their own explicit authorization.

## Execution

The executor must enforce the approved bounds. Stop if enforcement is unavailable.

- prevent duplicate paid execution
- reject widened parameters
- do not add retries or parallelism
- do not publish or mutate externally unless separately approved
- stop on security or cost-state mismatch

## Audit record

Record the Security Gate result, hashes, estimate, approval ID and consumption, safe parameter references, provider job identifier where applicable, duration, output verification, known cost, cleanup and deviations. Keep protected details in access-controlled records. Exclude secrets and private payloads from logs and public documents.

## Emergency overflow compute

Overflow compute used because the primary environment lacks capacity is exceptional, manually selected, and never an automatic default. It still requires the complete gate sequence for every execution.

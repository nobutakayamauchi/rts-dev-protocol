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

### External skills

Apply this K10 example when a repository discovers, updates or resumes work with third-party skills. An agent may follow instructions embedded in a popular listing and run a bundled script ([JFrog case study](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)). Keep every candidate outside automatic discovery paths until review.

1. **Isolate.** Inspect the entire package as read-only data in a bounded environment with no credentials, network access or host mounts. Do not load instructions into an agent, install dependencies or run hooks. Compare the source and file inventory with the last reviewed version. Keep unreadable files, unresolved dependencies and unreviewed changes in quarantine.
2. **Verify.** Use a verifier maintained independently of the candidate. The inspector and independent approver use distinct Ed25519 keys. Both sign the same decision bound to the source `owner/repo`, full commit SHA, target path, digest covering every file, policy version, scope, expiry and approval ID. Manage trust records, public keys and revocations outside the candidate and its author's control. Reject substituted keys, stale policy, missing evidence or unavailable verification.
3. **Decide.** Only a verified `ALLOW` for this exact package and use can proceed to cost estimation. Stop on `BLOCK` or `UNKNOWN`. Keep the single-use execution approval below separate. Before dispatch, including handoffs and restarts, recheck the immutable copy, scope, expiry and revocations. Reinspect changes and obtain fresh approvals. Stop if the executor cannot enforce the approved limits.
4. **Respond.** On a new finding, suspend affected work, revoke trust in the version and preserve evidence privately. Identify previous runs and isolate exposed environments. If credentials may have leaked, have an authorized operator invalidate sessions and rotate credentials from a clean device. Reassess a previous version under the current policy before rollback.

A signature authenticates a decision. Detection quality needs [independent testing](checklists/pr_review_checklist.md#外部スキルの導入と更新) in `Ultimate Loop`. Keep signing keys, private rules, thresholds, raw findings and private repository references out of public logs and PRs. Record a protected evidence reference on the existing job. For publication, use a separately signed report on releasable fixtures with the policy version, sample counts, misses, false positives, unknowns and verification instructions. Never publish a private receipt by editing out signed fields.

## Cost and consequence estimate

After SECURITY_PASS, show the proposed limits and effects.

- provider, account/project, region, and operation
- resource size, model/API, CPU, memory, accelerator, runtime, parallelism, and retries
- input/output transfer and retention assumptions
- maximum monetary estimate or a reason execution must stop
- external side effects, publication, or mutation
- cancellation, rollback, and cleanup behavior

Limit execution to one task with bounded runtime and input, no automatic retry and no paid automatic fallback. Stop if an upper bound on cost or impact cannot be established. Record a zero cost explicitly for unpaid operations.

When [comparing service providers](checklists/pr_review_checklist.md#接続先を替えても同じ仕事ができるか), check permitted access, retention, output quality and freshness before ranking by cost. Record the applicable terms and price version, effective date, tier, quota scope and window, usage already shared across callers, and units per operation. Count failed attempts against quotas where required, even when they incur no charge. Recheck these assumptions before dispatch. A quote neither reserves capacity nor authorizes a switch.

[Provider loss](checklists/pr_review_checklist.md#事業者やアカウントが停止したとき) can remove the original receipt as well as the service. Keep an independently readable checkpoint. A pause flag only reduces access. Removing it cannot approve an old operation. Require evidence of the previous outcome before proposing another attempt.

## Approval

An authorized human approves one specific execution. Review of a design, a PR merge, a project decision, passing tests or a previous run cannot authorize it. A project decision ID may link the records but cannot substitute for the execution approval.

Record a unique approval ID, approver, issue and expiration times, security result, input hash, exact command and parameters, provider, account, region, limits, expected effects, cleanup and rollback plan. For an entirely local operation, mark provider, account and region as inapplicable where appropriate. Always include the approver, expiration, input hash and execution bounds. Reference credentials by safe identifiers only. A change to any bound value invalidates the approval. Repeat inspection and estimation as needed and obtain a fresh decision.

Reject missing, expired, revoked, already consumed or mismatched approvals. Check and consume the approval atomically before dispatch. If dispatch status is uncertain, reconcile the original job before considering a new request. Never automatically resubmit. Publication and external writes each require their own explicit authorization.

### Single-use permission for a local measurement

This [review example](checklists/pr_review_checklist.md#単回実行の許可と再開) covers one local read and measurement. It grants no permission to fetch code, send data, publish or change the input.

- Show the operator the action, target revision, input, scope, limits and expiry together. Require a separate human execution signature covering that request. In this example the permit lasts at most five minutes. The trusted executor applies only permissions allowed by both the permit and current policy. Reject any mismatch, stop order or revocation. Hold if the time, policy or ledger cannot be verified.
- Give the intended operation a stable identity across retries and handoffs. All workers must share the same protected ledger. Atomically claim both the approval ID and the operation, then commit before starting. Changing the approval ID alone cannot authorize a duplicate.
- A crash after consumption can leave zero confirmed starts. Keep the permit spent, preserve the job reference and reconcile the outcome before any further action. Never initialize a replacement ledger or restore an older copy to retry.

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

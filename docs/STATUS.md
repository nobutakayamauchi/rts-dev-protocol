# rts-dev-protocol Status

Status: PARTS / DEV-PROTOCOL / INVENTORY RECORDED

rts-dev-protocol is the development protocol and AI implementation procedure shelf for the RTS ecosystem.

It is a component repository, not RTS core.

It is not RTS-AGE.

It is not a runtime implementation repository.

It is not a product repository.

It is not a business workflow repository.

The [public procedure inventory](inventory/public_procedures.md) records the initial review. Adoption decisions remain open. The [security, cost and approval procedure](security_cost_approval_protocol.md) remains a proposal.

## Current Position

This repository should hold reusable development procedures that help AI-assisted work remain reviewable, scoped, and reversible.

Its purpose is to define how work should be prepared, constrained, reviewed, and handed off across RTS-related repositories.

Allowed by default:

- document AI implementation contracts
- add PR review checklists
- add repository rescue procedures
- document Codex task boundaries
- document safe branch, PR, and merge patterns
- document review-first and rollback-cheap development procedures
- separate facts, assumptions, unverified material, risks, and open questions

Prohibited by default:

- adding product implementation code
- adding runtime implementation code
- adding RTS core canonical records
- adding secrets or credentials
- adding connector implementation
- adding business delivery workflows
- turning this repository into RTS-AGE
- turning this repository into a deployment system
- broad refactors without an inventory decision

## Boundary

RTS defines the protocol and canonical reconstructability rules.

RTS-AGE may execute or prepare implementation artifacts.

Product repositories own their product-specific code and delivery behavior.

Component repositories own their own manifests, drives, packs, skills, and design material.

rts-dev-protocol should define development procedure and review discipline across those repositories without absorbing their implementation details.

## Minimum Alive Definition

This repository is considered Minimum Alive when:

1. Its role as a development protocol shelf is explicit.
2. Its boundaries from runtime, product, protocol, and business repositories are clear.
3. Its next inventory pass is documented.
4. It can guide AI-assisted development without becoming an execution system.
5. No runtime behavior, product behavior, or canonical RTS data is changed by the rescue documentation itself.

## Current Decision

Keep this repository.

Treat it as a parts shelf for RTS-compatible development protocol, AI implementation contracts, and review procedures.

Do not expand it into runtime, product, deployment, or business workflow implementation without a separate decision record.

## Development Kernel review

The [design direction](architecture/RTS_DEVELOPMENT_KERNEL_V1.md) dates to 2026-08-04. The [13 design artifacts](inventory/dev_protocol_inventory.md) remain under review. Kernel draft revision `1.2-draft` updates the YAML contracts within the v1 proposal. The review must pin a commit and the exact suite before assigning any role. There is no approval for a rollout or RTS integration.

The [contract validation guide](kernel_validation.md) adds a local deterministic control suite and pinned HIKARI replay evidence. The [exact-candidate review procedure](merge_review_packet.md) adds detached signature controls and a separate Python-to-Node recovery test. Actual cross-model migration, independently authenticated human approvals and device observation remain unverified.

The [first sandbox report](https://github.com/nobutakayamauchi/rts-dev-protocol/pull/2#issuecomment-5174953701) covers the earlier `36eb72d` draft. Its [evidence](https://github.com/nobutakayamauchi/codex-connector-test/blob/d6b200b9e2da912cbc47cbf38b87e4106bf7cf1f/.rts-dev/EVIDENCE.yaml#L51-L63) describes same-session recovery. An [open scope objection](https://github.com/nobutakayamauchi/codex-connector-test/pull/3#discussion_r3709814592) concerns storing Kernel contracts in that fixture. Treat the trial as historical evidence only. Direct human observation and cross-model recovery require their own records. See [next actions](NEXT.md) for the limits of the offline replay.

### Proposed boundaries

#### RTS

RTS is the separate trust and reconstruction foundation. It owns canonical decision, authority, evidence, transition, checkpoint, integrity, and reconstruction rules.

RTS is not changed by the current Kernel Draft PR. RTS must remain independently usable without this repository or any provider/runtime adapter.

#### RTS Development Kernel

This repository owns:

- core development constitution;
- work/project/state/test/evidence contracts;
- AI/tool/execution/repository adapter contracts;
- model and software migration policy;
- repository protection classes;
- human authority and stopping rules;
- reviewable templates and derived read-only views.

#### RTS-AGE

RTS-AGE is a replaceable execution engine that may later run approved Kernel contracts. It cannot manufacture approval or canonical RTS state.

#### Connected repositories

Products, runtimes, governance repositories, components, sandboxes, and RTS itself retain local ownership and would receive only thin, version-pinned repository adapters.

### Draft contents

- Kernel architecture;
- Core Constitution;
- Adapter Contract;
- Human Authority Contract;
- Repository Class Policy;
- Model Migration Policy;
- Project/State/Tests/AI Profile templates;
- RTS TRUST_CORE Adapter Draft;
- protocol inventory;
- derived read-only HTML view.

### Safety rules for this proposal

- no direct default-branch write for material work;
- no automatic merge or deployment;
- no self-approval or authority expansion;
- no automatic RTS canonical write;
- no signed-history rewrite;
- no automatic multi-repository mutation;
- no secrets or protected data without separate authorization;
- no success claim without evidence;
- no lowering protection because AI budget is exhausted.

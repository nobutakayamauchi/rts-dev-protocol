# rts-dev-protocol

Structure-first development protocol for AI-operable business systems, with commander, meter, and modular split-ready architecture.

Status: PARTS / DEV-PROTOCOL / MINIMUM ALIVE

rts-dev-protocol is the development protocol shelf for the RTS ecosystem.

It holds reusable development rules, AI implementation contracts, PR hygiene notes, review checklists, and repository rescue procedures.

It is not RTS core.

It is not RTS-AGE.

It is not a runtime implementation repository.

It is not a product repository.

## Purpose

The purpose of this repository is to keep development procedure material separate from product, runtime, protocol, and component repositories.

Use this repository for:

- AI implementation contracts
- Codex task boundaries
- PR review checklists
- documentation-only rescue patterns
- repository classification workflows
- safe iteration procedures
- rollback and review notes
- review of pre-execution security, cost, approval, and audit procedures

Do not use this repository for:

- product code
- runtime code
- canonical RTS protocol records
- secrets or credentials
- connector implementation
- business delivery workflows

## Current inventory and next review

Start with the [public procedure inventory](docs/inventory/public_procedures.md). It covers 47 procedures from 14 public repositories. Check the affected entries against their sources when something changes. A classification such as `READY` does not grant permission to execute a procedure.

See [status](docs/STATUS.md) and [next actions](docs/NEXT.md) for review boundaries and remaining decisions.

## Proposed pre-execution procedure

[Security → Cost → Approval](docs/security_cost_approval_protocol.md) is a proposal under review (inventory K10, `RISKY`). It describes how to inspect untrusted inputs, bound costs and effects, and obtain single-use approval before consequential work. Each adopting repository needs a separate review decision. Merging this document grants no execution authority and establishes no ecosystem-wide mandate.

## Development Kernel proposal

The [Kernel inventory](docs/inventory/dev_protocol_inventory.md) tracks 13 design artifacts. The public inventory above evaluates reusable procedures across repositories. Their categories and counts serve different purposes. The K entries in the public inventory describe the versions cited there.

The draft separates the RTS trust and reconstruction rules from reusable development contracts. It allows an adapter to prepare evidence under a fixed scope. A person decides whether to approve a role, a merge or a rollout. The Kernel cannot approve its own work. RTS must run and reconstruct its history independently.

- [Architecture and responsibilities](docs/architecture/RTS_DEVELOPMENT_KERNEL_V1.md)
- [Core Constitution](docs/contracts/DEVELOPMENT_KERNEL_CORE_CONSTITUTION_V1.md)
- [Adapter contract](docs/contracts/ADAPTER_CONTRACT_V1.yaml)
- [Human authority](docs/contracts/HUMAN_AUTHORITY_CONTRACT_V1.md)
- [Repository protection](docs/policies/REPOSITORY_CLASS_POLICY_V1.yaml)
- [Model migration](docs/policies/MODEL_MIGRATION_POLICY_V1.yaml)
- [Blocked RTS proposal](docs/contracts/RTS_TRUST_CORE_ADAPTER_DRAFT_V1.md)
- [Read-only HTML summary](docs/html/RTS_DEVELOPMENT_KERNEL_V1.html)

See the [local contract checks and evidence limits](docs/kernel_validation.md) for the repeatable counterexample suite and the [exact-candidate review packet](docs/merge_review_packet.md) for the separate human decision.

The design direction recorded in August is distinct from approval of these draft contracts. The [review sequence and outstanding evidence](docs/NEXT.md) apply before further trials. No automatic adoption, publication, payment, external contact, authority expansion or canonical write follows from this proposal.

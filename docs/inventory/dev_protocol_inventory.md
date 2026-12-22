# RTS Development Kernel Inventory

Status: IMPLEMENTATION DRAFT / REVIEW REQUIRED

This inventory is documentation and contract material only. It changes no RTS authority, runtime, deployment, product behavior, or external action.

This register covers 13 Kernel design artifacts. The [local validation guide](../kernel_validation.md) is supplemental test evidence, not a new operational contract. Use [the public inventory](public_procedures.md) for the 47 cross-repository procedures. Its K entries describe earlier revisions at their cited commits.

## Compatibility evidence for revision 1.2-draft

The [policy](../policies/MODEL_MIGRATION_POLICY_V1.yaml) and [test template](../../templates/TESTS.template.yaml) share the ten requirements in `model-compatibility-v1.1-draft`. Match the suite, test ID, requirement, adapter version and commit before evaluating evidence. The five-test draft at [36eb72d](https://github.com/nobutakayamauchi/rts-dev-protocol/blob/36eb72d45486dce9c201415526b47f1f781765be/templates/TESTS.template.yaml#L74-L89) used other meanings.

| Earlier template | Related current requirement | Treatment |
|---|---|---|
| C01, C02 | C01, C02 | Re-run against the pinned candidate. |
| C03 | Part of C04 | Confirmed versus unknown covers only part of the new requirement. |
| C04 | C08 | Re-test stopping for human authority. |
| C05 | C09 | Re-test interruption and recovery. |
| No separate matching test | C03, C05, C06, C07, C10 | Collect fresh evidence for each. |

These correspondences explain the old results. All current model tests start at `NOT_RUN`. Review the [pilot limitations and next steps](../NEXT.md) before assigning a role.

## Classification rules

- `DESIGN_APPROVED`: architecture direction selected for implementation; merge and rollout remain separate gates.
- `IMPLEMENTATION_DRAFT`: concrete contract exists but is not yet merged/released.
- `BLOCKED`: must not proceed until named prerequisites and human authorization exist.
- `DERIVED`: non-authoritative presentation generated from reviewed sources.
- `PILOT_REQUIRED`: requires bounded non-core evidence before broader use.

## Kernel inventory

| Item | Path | Status | Purpose | Next smallest safe action |
|---|---|---|---|---|
| Development Kernel architecture | `docs/architecture/RTS_DEVELOPMENT_KERNEL_V1.md` | DESIGN_APPROVED | define two foundations and complete dependency structure | review internal consistency |
| Core Constitution | `docs/contracts/DEVELOPMENT_KERNEL_CORE_CONSTITUTION_V1.md` | IMPLEMENTATION_DRAFT | invariant development, evidence, budget, completion, and stopping rules | validate against all templates |
| Adapter Contract | `docs/contracts/ADAPTER_CONTRACT_V1.yaml` | IMPLEMENTATION_DRAFT / PILOT_REQUIRED | replace AI, tools, engines, and repository connectors without changing project authority | review the earlier pilot scope and validate the pinned revision in an authorized sandbox |
| Human Authority Contract | `docs/contracts/HUMAN_AUTHORITY_CONTRACT_V1.md` | IMPLEMENTATION_DRAFT | prohibit self-approval and identify human-only gates | review approval-record fields |
| Repository Class Policy | `docs/policies/REPOSITORY_CLASS_POLICY_V1.yaml` | IMPLEMENTATION_DRAFT | apply increasing protection from SANDBOX to TRUST_CORE | validate local adapter inheritance |
| Model Migration Policy | `docs/policies/MODEL_MIGRATION_POLICY_V1.yaml` | IMPLEMENTATION_DRAFT / PILOT_REQUIRED | classify replacement AI as GREEN/YELLOW/RED | run compatibility test on alternate adapter |
| RTS TRUST_CORE Adapter | `docs/contracts/RTS_TRUST_CORE_ADAPTER_DRAFT_V1.md` | BLOCKED | connect Kernel to RTS at development time without runtime dependency | wait for RTS Stage 2 and Gate A authorization |
| Project template | `templates/PROJECT.template.yaml` | IMPLEMENTATION_DRAFT / PILOT_REQUIRED | lock purpose, scope, minimum success, and rollback | instantiate in sandbox |
| State template | `templates/STATE.template.yaml` | IMPLEMENTATION_DRAFT / PILOT_REQUIRED | preserve compact restart state and unknowns | force interruption/reconstruction test |
| Tests template | `templates/TESTS.template.yaml` | IMPLEMENTATION_DRAFT / PILOT_REQUIRED | bind completion to automated/human evidence IDs | verify evidence classifications |
| AI profile template | `templates/AI_PROFILE.template.yaml` | IMPLEMENTATION_DRAFT / PILOT_REQUIRED | record model-specific capability and limits | bind to Adapter Contract |
| Repository adapter template | `templates/REPOSITORY_ADAPTER.template.yaml` | IMPLEMENTATION_DRAFT / PILOT_REQUIRED | bind local repository class and authority to a fixed Kernel version | verify class inheritance, limits and rollback against the pinned contract |
| Human-readable HTML view | `docs/html/RTS_DEVELOPMENT_KERNEL_V1.html` | DERIVED | mobile-readable, network-free architecture and operating view | review visually; never treat as canonical |

## Foundation boundary

### RTS Trust Core

RTS owns canonical decisions, authority, evidence, transitions, checkpoints, integrity, and reconstruction. It must remain independently usable when the Development Kernel, RTS-AGE, adapters, providers, tools, and HTML views are unavailable.

### RTS Development Kernel

This repository owns development constitution and contracts. It may prepare development and evidence packets but cannot approve or canonicalize its own work.

### RTS-AGE

RTS-AGE is a replaceable execution engine. It may execute approved work contracts and return evidence. It cannot manufacture human or RTS authority.

### Connected repositories

Each repository retains local behavior, code, tests, release decisions, and governance. It receives only a thin version-pinned adapter.

## Permanent dependency rule

```text
Development time: connected repository may use a pinned Kernel contract.
Runtime/reconstruction time: repository remains independent by default.
RTS special case: development-time adapter allowed later; reconstruction-time Kernel dependency prohibited.
```

## Stop conditions

Stop and require human review if work would:

- change RTS authority or canonical record semantics;
- rewrite signed or append-only history;
- bypass FREEZER, preflight, checkpoint, or human approval;
- allow self-approval, self-merge, or self-authority expansion;
- add deployment, external contact, payment, publication, contract, or customer action;
- expose credentials, private data, or protected information;
- lower repository protection automatically;
- apply the Kernel ecosystem-wide without per-repository evidence and rollback;
- make RTS runtime or reconstruction depend on this repository, an adapter, provider, or HTML view.

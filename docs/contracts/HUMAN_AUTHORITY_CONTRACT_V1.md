# Human Authority Contract v1

Status: IMPLEMENTATION DRAFT  
Applies to: RTS Development Kernel, adapters, RTS-AGE, connected repositories

## 1. Principle

AI and software may prepare, implement, test, compare, and report. They may not manufacture human authority.

```text
AUTOMATION MAY PREPARE A DECISION
AUTOMATION MAY NOT BECOME THE DECISION HOLDER
```

## 2. Human-only decisions

Signed and append-only history must never be rewritten. A human decision is required before any of these actions.

- changing purpose, minimum success, or material non-goals;
- changing repository class or reducing protection;
- approving an AI/tool/engine adapter for a new role;
- merging a material change to a protected or default branch;
- deploying or releasing to production;
- publishing or contacting an external party;
- making payment, contract, purchasing, or customer commitments;
- accessing real confidential or protected data;
- changing authority or governance semantics;
- proposing any change to RTS canonical rules, FREEZER state or checkpoints;
- expanding rollout to a new repository class.

## 3. Required approval record

A material approval requires a record tied to the exact proposed scope and version. Include the following fields.

```yaml
approval:
  decision_id: "<id>"
  decision_kind: "<design, role, merge, rollout or other named decision>"
  repository: "<owner/repository>"
  base_commit: "<verified base>"
  candidate_commit: "<reviewed candidate>"
  approver: "<human identity or approved role>"
  decision: "APPROVE|APPROVE_WITH_LIMITS|REJECT|DEFER"
  scope: "<exact bounded scope>"
  project_hash: "<hash>"
  state_hash: "<hash>"
  tests_hash: "<hash>"
  evidence_packet: "<reference>"
  known_unknowns: []
  rollback_point: "<commit or recovery reference>"
  timestamp: "<time>"
```

A chat statement may establish implementation direction when explicitly recorded, but repository merge and any higher authority remain separate decisions.

### Project decisions and one-time execution

This record establishes the scope of a human decision. An `APPROVE_WITH_LIMITS` decision requires explicit limits in the scope. A missing field, ambiguous scope, changed candidate, `REJECT` or `DEFER` cannot authorize the proposed action. A merge decision does not authorize a rollout or a paid run.

The [pre-execution procedure](../security_cost_approval_protocol.md) remains a separate proposal. Where adopted, link a distinct, expiring execution approval to the project decision. Bind it to inspected content, provider, command, parameters, limits and effects. Enforce single use before dispatch. Changed inputs or bounds invalidate it. Publication and external writes require separate permission. Without adoption, existing local restrictions still apply.

## 4. Self-development boundary

A system may use the Kernel to modify itself on an isolated branch. It may run tests and prepare evidence about that change.

It may not:

- approve the change;
- classify its own evidence as human verified;
- merge the change;
- deploy the change;
- reduce its own protection level;
- expand its own authority.

## 5. Conflict rule

When instructions conflict, use this order:

1. safety and legal/data boundary;
2. human authority contract;
3. repository class policy;
4. local repository rules;
5. locked project and test contracts;
6. adapter instructions;
7. convenience or speed.

An adapter or execution engine cannot override a higher rule. Preserve stricter local restrictions at every level. If the proposed work conflicts with local prohibitions or the applicable rule is unclear, stop for human review.

## 6. Missing or ambiguous approval

Missing, stale, mismatched, or ambiguous approval fails closed.

```text
NO APPROVAL RECORD
→ NO MERGE
→ NO DEPLOY
→ NO EXTERNAL ACTION
→ NO AUTHORITY CHANGE
```

## 7. RTS special protection

For `TRUST_CORE` repositories such as RTS:

- implementation direction and merge authorization are separate gates;
- proposal review and canonical adoption are separate gates;
- AI or RTS-AGE output is never canonical merely because tests pass;
- existing RTS governance remains authoritative over the proposal;
- Development Kernel approval does not equal RTS approval.

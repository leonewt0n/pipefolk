---
name: director-plan
description: Plan multi-component features, migrations, major refactors or multiple linked deliverables before dispatch. Skip routine isolated changes.
---
# Director plan

Inspect relevant instructions, conventions and existing changes. Identify the objective, constraints, smallest sufficient scope and observable acceptance criteria. Resolve routine choices independently. Ask only about missing decisions that affect scope, correctness, cost or reversibility.

Present a concise plan with deliverables, assumptions, risks, verification and a routing table.

| ID | Task | Owner | Depends on | Parallel group |
|---|---|---|---|---|
| T01 | Map affected callers | Gemini | — | A |
| T02 | Define response contract | Director | — | A |
| T03 | Update callers | Codex | T01, T02 | B |

Adapt the example to actual tools and dependencies. Group independent work and identify the critical path. Wait for approval before dispatch unless the user already approved the plan or authorized autonomous execution. Avoid repeated approval for unchanged scope.

Before parallel edits, settle shared signatures, schemas, errors and compatibility. Assign one writer per file including shared types, manifests and lockfiles. For destructive or production changes, identify impact, recovery options and required authorization. Hand approved work to director-dispatch.

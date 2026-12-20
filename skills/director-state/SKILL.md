---
name: director-state
description: Maintain Director-only state for approved complex projects, long-running work, handoffs or context recovery. Skip one-off tasks.
---
# Director state

Use project-root state.md and .tasks/<task_id>.md. Check existing files first. Preserve unrelated content and choose an isolated project-specific directory if names collide. Keep orchestration files out of commits unless requested or already tracked.

Only the Director reads or writes state.md. Exclude it from worker inputs and scans. Extract only relevant decisions for workers. Maintain a compact snapshot with objective, acceptance criteria, constraints, finalized decisions, contracts, file ownership, verification, blockers and next actions.

| ID | Owner | Status | Dependencies | Artifact | Job ID |
|---|---|---|---|---|---|

Move PENDING → READY → RUNNING → REVIEW → VERIFIED. Record BLOCKED, FAILED or CANCELLED as needed. Worker completion means REVIEW. Only the Director verifies.

Use unique task IDs and one writer per substantial artifact. Include findings, paths, assumptions, evidence and unresolved risks. Avoid duplicating source code. If storage is separate, transfer a compact summary and have the Director persist it locally. Never store secrets, raw chats or transcripts.

Refresh at milestones, contract changes, failures and before handoff. Replace stale entries. On resume, reconcile state with actual files, active jobs and checks before restarting work. Continue from the last confirmed milestone.

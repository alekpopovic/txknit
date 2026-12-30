# 088 · Qualify v1.1.0

Milestone v1.1.0 · SQLite adapter · 8/8 · Effort high · Requires 087

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/11-v1.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 088.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v1.1.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include adapters/sqlite, integration/sqlite, docs/sqlite.md. Follow the existing layout where it differs. Phase goal — Provide a documented SQLite compatibility profile without weakening PostgreSQL defaults.

## Required evidence

Real file-backed tests prove transaction, lock and savepoint behavior. PostgreSQL-only features fail explicitly. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/088.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

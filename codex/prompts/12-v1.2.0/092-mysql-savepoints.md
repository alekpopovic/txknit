# 092 · MySQL savepoints

Milestone v1.2.0 · MySQL adapter · 4/8 · Effort high · Requires 091

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/12-v1.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 092.

## Deliverable

Run the common nested scope suite with server-safe generated identifiers. Map missing savepoints and release errors to terminal failure.

Likely locations for this phase include adapters/mysql, integration/mysql, docs/mysql.md. Follow the existing layout where it differs. Phase goal — Add a carefully bounded MySQL InnoDB profile.

## Required evidence

Rollback a nested optional change and retain an earlier parent change. Force missing savepoint handling and verify no false success.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/092.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

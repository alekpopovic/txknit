# 094 · MySQL order sample

Milestone v1.2.0 · MySQL adapter · 6/8 · Effort medium · Requires 093

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/12-v1.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 094.

## Deliverable

Adapt the order example for MySQL with explicit affected-row checks, uniqueness handling, UTC dates and deterministic lock ordering.

Likely locations for this phase include adapters/mysql, integration/mysql, docs/mysql.md. Follow the existing layout where it differs. Phase goal — Add a carefully bounded MySQL InnoDB profile.

## Required evidence

Run concurrent duplicate orders plus an out-of-stock case. Confirm no oversell or double decrement on a separate connection.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/094.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

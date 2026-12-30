# 086 · Embedded example

Milestone v1.1.0 · SQLite adapter · 6/8 · Effort medium · Requires 085

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/11-v1.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 086.

## Deliverable

Provide a local inventory CLI with a file-backed database, explicit migrations and named steps for a stock movement. Include Windows-friendly path handling.

Likely locations for this phase include adapters/sqlite, integration/sqlite, docs/sqlite.md. Follow the existing layout where it differs. Phase goal — Provide a documented SQLite compatibility profile without weakening PostgreSQL defaults.

## Required evidence

Run twice on the same temporary path with a repeated request ID. Validate persistent state, rejected overdraw and orderly close.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/086.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

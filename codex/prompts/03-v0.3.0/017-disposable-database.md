# 017 · Disposable database

Milestone v0.3.0 · PostgreSQL first · 1/8 · Effort medium · Requires 016

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/03-v0.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 017.

## Deliverable

Create an isolated PostgreSQL fixture with pinned image, random host port, readiness check, unique test schema and teardown on failure. Document explicit opt-in and reject non-test DSNs.

Likely locations for this phase include adapters/pgxv5, adapters/stdsql, internal/contract, integration/postgres. Follow the existing layout where it differs. Phase goal — Deliver the first working PostgreSQL path via pgx v5 and database/sql.

## Required evidence

Run two fixtures concurrently, verify schema isolation, then inject setup failure and check cleanup. No credentials appear in output.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/017.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

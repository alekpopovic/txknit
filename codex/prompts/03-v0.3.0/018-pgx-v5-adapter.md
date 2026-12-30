# 018 · pgx v5 adapter

Milestone v0.3.0 · PostgreSQL first · 2/8 · Effort medium · Requires 017

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/03-v0.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 018.

## Deliverable

Add a separate pgx Go module with explicit dependency on core. Wrap pgxpool BeginTx, expose a limited query interface and propagate tx options. Account for pgx cancellation semantics.

Likely locations for this phase include adapters/pgxv5, adapters/stdsql, internal/contract, integration/postgres. Follow the existing layout where it differs. Phase goal — Deliver the first working PostgreSQL path via pgx v5 and database/sql.

## Required evidence

Assert both steps see the same pg_backend_pid and transaction ID. A constraint failure leaves the pool usable with max connections set to one.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/018.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

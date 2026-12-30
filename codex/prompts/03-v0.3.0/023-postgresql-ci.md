# 023 · PostgreSQL CI

Milestone v0.3.0 · PostgreSQL first · 7/8 · Effort medium · Requires 022

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/03-v0.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 023.

## Deliverable

Create least-privilege CI jobs for the selected minimum and current Go versions, PostgreSQL integration, vet, race and all Go modules. Pin reviewed action revisions. Never use production credentials.

Likely locations for this phase include adapters/pgxv5, adapters/stdsql, internal/contract, integration/postgres. Follow the existing layout where it differs. Phase goal — Deliver the first working PostgreSQL path via pgx v5 and database/sql.

## Required evidence

Validate workflow syntax and reproduce commands locally. Demonstrate the dedicated integration command fails when the required database is absent instead of skipping.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/023.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

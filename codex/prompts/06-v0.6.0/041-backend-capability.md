# 041 · Backend capability

Milestone v0.6.0 · Savepoints · 1/8 · Effort high · Requires 040

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/06-v0.6.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 041.

## Deliverable

Define optional savepoint create, rollback-to and release operations. Require capability checks before processing a nested fragment and implement them for PostgreSQL.

Likely locations for this phase include savepoint.go, scope.go, adapters, integration/savepoints. Follow the existing layout where it differs. Phase goal — Support local recovery inside one parent transaction.

## Required evidence

An unsupported adapter rejects the plan before any writes. A plain plan continues to run unchanged.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/041.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

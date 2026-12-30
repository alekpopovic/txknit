# 003 · Transaction ports

Milestone v0.1.0 · Core model · 3/8 · Effort high · Requires 002

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/01-v0.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 003.

## Deliverable

Define minimal generic Beginner[Q] and Tx[Q] contracts for Begin, Queries, Commit and Rollback with contexts. Keep control methods out of the application-facing query surface. Add compile-time fake conformance.

Likely locations for this phase include go.mod, doc.go, plan.go, plan_test.go. Follow the existing layout where it differs. Phase goal — Build a plan without opening a database connection.

## Required evidence

A fake handle with only Exec-like behavior composes. Neither a PostgreSQL import nor a pool is needed to test core.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/003.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

# 044 · Recoverable children

Milestone v0.6.0 · Savepoints · 4/8 · Effort high · Requires 043

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/06-v0.6.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 044.

## Deliverable

Introduce an explicit recovery predicate for selected domain failures only. Roll back to the savepoint and release it before invoking recovery. All cleanup failures poison the parent.

Likely locations for this phase include savepoint.go, scope.go, adapters, integration/savepoints. Follow the existing layout where it differs. Phase goal — Support local recovery inside one parent transaction.

## Required evidence

A handled optional coupon failure allows the order to commit. Failed rollback-to, cancellation or failed release prevents outer commit.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/044.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

# 046 · Borrowed transactions

Milestone v0.6.0 · Savepoints · 6/8 · Effort high · Requires 045

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/06-v0.6.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 046.

## Deliverable

Provide an explicit RunIn variant with caller-owned finalization, tentative output and no internal replay. Document responsibility for handling failure and commit outcome.

Likely locations for this phase include savepoint.go, scope.go, adapters, integration/savepoints. Follow the existing layout where it differs. Phase goal — Support local recovery inside one parent transaction.

## Required evidence

Assert RunIn never commits or rolls back its owner, even on failure. A caller rollback removes all successful borrowed operations.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/046.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

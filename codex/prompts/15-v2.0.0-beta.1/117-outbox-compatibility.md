# 117 · Outbox compatibility

Milestone v2.0.0-beta.1 · Migration and parity · 5/8 · Effort high · Requires 116

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/15-v2.0.0-beta.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 117.

## Deliverable

Demonstrate v1 and v2 workers sharing one PostgreSQL outbox during a rolling upgrade. Use expand/contract schema changes and forbid destructive changes during coexistence.

Likely locations for this phase include cmd/txknit-migrate, docs/migration, examples, adapters, contrib. Follow the existing layout where it differs. Phase goal — Move all supported integrations to v2 and rehearse reversible consumer upgrades.

## Required evidence

Race two worker versions, force lease expiry, verify stale acknowledgements fail, roll back the v2 worker and drain with v1.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/117.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

# 049 · Outbox schema

Milestone v0.7.0 · Transactional outbox · 1/8 · Effort high · Requires 048

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/07-v0.7.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 049.

## Deliverable

Design explicit PostgreSQL up/down SQL for event ID, tenant, topic, payload, created time, available time, attempts, lease owner/token, expiry and delivered time. Add uniqueness and partial indexes.

Likely locations for this phase include outbox, integration/outbox, examples/outbox, docs/outbox.md. Follow the existing layout where it differs. Phase goal — Persist business writes and events together with at-least-once relay semantics.

## Required evidence

Exercise up, rollback on disposable data and reapply. Check pending lookup plan on representative rows and tenant-scoped idempotency.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/049.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

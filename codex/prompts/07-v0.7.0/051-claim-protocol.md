# 051 · Claim protocol

Milestone v0.7.0 · Transactional outbox · 3/8 · Effort high · Requires 050

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/07-v0.7.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 051.

## Deliverable

Claim ready rows in short transactions using FOR UPDATE SKIP LOCKED and an atomic lease update with a unique token. Use database time for expiry and publish only after claim commit.

Likely locations for this phase include outbox, integration/outbox, examples/outbox, docs/outbox.md. Follow the existing layout where it differs. Phase goal — Persist business writes and events together with at-least-once relay semantics.

## Required evidence

Two workers claim disjoint batches. An expired lease is reclaimed and a stale owner cannot acknowledge the row.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/051.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

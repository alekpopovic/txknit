# 055 · Crash-window drill

Milestone v0.7.0 · Transactional outbox · 7/8 · Effort high · Requires 054

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/07-v0.7.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 055.

## Deliverable

Test worker death after publish but before acknowledgement, lease expiry and redelivery. Specify ordering limits, retention windows, lag monitoring and how operators replay safely.

Likely locations for this phase include outbox, integration/outbox, examples/outbox, docs/outbox.md. Follow the existing layout where it differs. Phase goal — Persist business writes and events together with at-least-once relay semantics.

## Required evidence

Use a controlled clock or test-only lease expiry. Capture two deliveries, one consumer side effect and a final acknowledged event without claiming exactly-once delivery.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/055.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

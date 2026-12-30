# 033 · Replay contract

Milestone v0.5.0 · Retry policy · 1/8 · Effort high · Requires 032

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/05-v0.5.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 033.

## Deliverable

Add an opt-in replay-safe declaration and retry options. Default to one total attempt. Reject inconsistent limits, unbounded policies and non-replayable steps when retries are requested.

Likely locations for this phase include retry.go, retry_test.go, adapters/pgxv5, integration/retry. Follow the existing layout where it differs. Phase goal — Replay only an explicitly replayable plan after a confirmed abort.

## Required evidence

Invalid policy fails preflight. A normal plan with a retryable error still executes exactly once by default.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/033.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

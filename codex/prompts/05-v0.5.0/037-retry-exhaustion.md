# 037 · Retry exhaustion

Milestone v0.5.0 · Retry policy · 5/8 · Effort high · Requires 036

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/05-v0.5.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 037.

## Deliverable

Expose a bounded attempt summary with final cause and terminal reason. Stop on failed cleanup with uncertain state, budget exhaustion or deadline. Preserve stable stage labels.

Likely locations for this phase include retry.go, retry_test.go, adapters/pgxv5, integration/retry. Follow the existing layout where it differs. Phase goal — Replay only an explicitly replayable plan after a confirmed abort.

## Required evidence

Exhaust exactly three total attempts and assert only two waits. No fourth Begin, stale data or unbounded error chain.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/037.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

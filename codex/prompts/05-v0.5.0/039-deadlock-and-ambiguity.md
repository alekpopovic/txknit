# 039 · Deadlock and ambiguity

Milestone v0.5.0 · Retry policy · 7/8 · Effort high · Requires 038

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/05-v0.5.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 039.

## Deliverable

Create an isolated two-row lock inversion with bounded timeouts and a separate lost-commit-ack adapter scenario. Require opt-in before replay and document reconciliation by operation ID.

Likely locations for this phase include retry.go, retry_test.go, adapters/pgxv5, integration/retry. Follow the existing layout where it differs. Phase goal — Replay only an explicitly replayable plan after a confirmed abort.

## Required evidence

One deadlock victim can replay after abort. A lost acknowledgement results in one commit attempt even with a large retry budget.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/039.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

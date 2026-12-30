# 034 · Driver classification

Milestone v0.5.0 · Retry policy · 2/8 · Effort high · Requires 033

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/05-v0.5.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 034.

## Deliverable

Use errors.As for SQLSTATE on both PostgreSQL paths. Allowlist serialization failure 40001 and deadlock 40P01 only when abort is confirmed. Keep business, unique and transport errors terminal by default.

Likely locations for this phase include retry.go, retry_test.go, adapters/pgxv5, integration/retry. Follow the existing layout where it differs. Phase goal — Replay only an explicitly replayable plan after a confirmed abort.

## Required evidence

Test wrapped driver errors, misleading error strings, 23505, EOF, canceled context and an unknown commit carrying a retryable-looking cause.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/034.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

# 057 · Lifecycle events

Milestone v0.8.0 · Observability · 1/8 · Effort high · Requires 056

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/08-v0.8.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 057.

## Deliverable

Define versioned metadata for plan start/end, attempt, step, recovery and final outcome. Preserve ordering and distinguish failed attempt from failed run.

Likely locations for this phase include observer.go, contrib/otel, examples/observability, benchmarks. Follow the existing layout where it differs. Phase goal — Expose useful, low-cardinality events without leaking business data.

## Required evidence

Golden-test success, savepoint recovery, retry and unknown commit sequences. Every started event has exactly one paired finish.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/057.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

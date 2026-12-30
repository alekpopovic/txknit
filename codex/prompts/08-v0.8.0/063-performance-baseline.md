# 063 · Performance baseline

Milestone v0.8.0 · Observability · 7/8 · Effort medium · Requires 062

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/08-v0.8.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 063.

## Deliverable

Benchmark direct fake execution versus plans of 1, 10 and 100 steps with telemetry disabled, no-op and recording. Record CPU, toolchain, sample count, allocations and methodology.

Likely locations for this phase include observer.go, contrib/otel, examples/observability, benchmarks. Follow the existing layout where it differs. Phase goal — Expose useful, low-cardinality events without leaking business data.

## Required evidence

Run repeated benchmark samples and preserve raw data plus a reproducible comparison. Separate fake overhead from database latency and set evidence-based regression thresholds.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/063.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

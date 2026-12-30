# 075 · Resource soak

Milestone v1.0.0 · Stable PostgreSQL API · 3/8 · Effort high · Requires 074

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/10-v1.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 075.

## Deliverable

Exercise small pools, heavy cancellation, slow observers and relay shutdown under a bounded load. Collect pool usage, goroutine profiles and allocations at steady state and after drain.

Likely locations for this phase include docs/v1, testdata/api, .github/workflows, CHANGELOG.md. Follow the existing layout where it differs. Phase goal — Freeze a documented contract that downstream Go applications can rely on.

## Required evidence

Compare to idle baseline with declared tolerances. No borrowed connections remain and any non-draining goroutine has an explanation or fix.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/075.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

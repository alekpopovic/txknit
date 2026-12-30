# 105 · Breaking-change record

Milestone v2.0.0-alpha.1 · Scoped v2 API · 1/8 · Effort high · Requires 104

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/14-v2.0.0-alpha.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 105.

## Deliverable

Write a decision record with concrete v1 failure examples for escaping views, borrowed ownership and runtime capability checks. Specify how distinct owned and borrowed result types improve diagnostics.

Likely locations for this phase include v2 development line, docs/v2, migration, testdata/v1. Follow the existing layout where it differs. Phase goal — Make step lifetime and transaction ownership visible in the type system.

## Required evidence

Show at least two compile-negative misuse cases. Record cost, alternatives, migration strategy and why a major path is justified.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/105.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

# 107 · Scoped operation API

Milestone v2.0.0-alpha.1 · Scoped v2 API · 3/8 · Effort high · Requires 106

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/14-v2.0.0-alpha.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 107.

## Deliverable

Replace unscoped callback state with Scope[Q] exposing Queries, Context and prior-result access while active. Keep standalone generic functions for typed binding and lookup.

Likely locations for this phase include v2 development line, docs/v2, migration, testdata/v1. Follow the existing layout where it differs. Phase goal — Make step lifetime and transaction ownership visible in the type system.

## Required evidence

A retained scope fails closed after its callback. Document the limits of preventing a captured raw driver handle in Go. Compile a minimal typed example.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/107.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

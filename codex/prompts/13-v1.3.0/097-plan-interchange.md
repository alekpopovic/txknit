# 097 · Plan interchange

Milestone v1.3.0 · Plan inspection tools · 1/8 · Effort medium · Requires 096

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/13-v1.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 097.

## Deliverable

Extend the detached v1 description with stable identifiers, dependencies, scope boundaries and replay declarations. Define a documented format version independent of module versions.

Likely locations for this phase include cmd/txknit, inspect, docs/inspection.md, testdata/plans. Follow the existing layout where it differs. Phase goal — Generate readable execution plans, compare revisions and diagnose unsafe changes offline.

## Required evidence

Round-trip current and older fixtures. Preserve order, reject unsupported major formats and exclude payloads, Go types with private fields and SQL.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/097.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

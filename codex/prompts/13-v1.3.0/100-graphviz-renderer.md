# 100 · Graphviz renderer

Milestone v1.3.0 · Plan inspection tools · 4/8 · Effort high · Requires 099

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/13-v1.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 100.

## Deliverable

Add DOT output with deterministic subgraphs per scope and a visible distinction between business steps and lifecycle boundaries. Keep rendering external and optional.

Likely locations for this phase include cmd/txknit, inspect, docs/inspection.md, testdata/plans. Follow the existing layout where it differs. Phase goal — Generate readable execution plans, compare revisions and diagnose unsafe changes offline.

## Required evidence

Snapshot DOT and parse with Graphviz in the tool test lane. Verify a CLI with no Graphviz installed can still emit source.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/100.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

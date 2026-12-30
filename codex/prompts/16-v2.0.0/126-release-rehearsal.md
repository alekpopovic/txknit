# 126 · Release rehearsal

Milestone v2.0.0 · Release qualification · 6/8 · Effort high · Requires 125

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/16-v2.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 126.

## Deliverable

Draft a dependency-ordered publishing checklist for root module, submodules, docs and CLI. Include correct semantic import paths, immutable tags, downstream fetch checks and a forward-fix plan.

Likely locations for this phase include docs/releases, CHANGELOG.md, .github, release, testdata/api. Follow the existing layout where it differs. Phase goal — Prepare a reproducible v2 release candidate with verifiable upgrade and rollback evidence.

## Required evidence

Resolve a candidate in an isolated local module proxy. Simulate a failed adapter release, pause dependents and rehearse recovery without moving a tag.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/126.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

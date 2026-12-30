# 121 · API freeze

Milestone v2.0.0 · Release qualification · 1/8 · Effort high · Requires 120

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/16-v2.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 121.

## Deliverable

Review all exported v2 declarations, package comments, zero values and extension contracts. Resolve deprecated alpha names. Save per-module baselines and verify the examples against the final names.

Likely locations for this phase include docs/releases, CHANGELOG.md, .github, release, testdata/api. Follow the existing layout where it differs. Phase goal — Prepare a reproducible v2 release candidate with verifiable upgrade and rollback evidence.

## Required evidence

Run API diff from beta, justify every change and ensure known invalid ownership examples fail to compile for the intended reason.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/121.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

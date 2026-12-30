# 106 · Module transition

Milestone v2.0.0-alpha.1 · Scoped v2 API · 2/8 · Effort medium · Requires 105

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/14-v2.0.0-alpha.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 106.

## Deliverable

On an isolated v2 development line update the root module path to /v2 and define versioned paths for independently versioned adapters. Preserve the v1 reference and its maintenance instructions.

Likely locations for this phase include v2 development line, docs/v2, migration, testdata/v1. Follow the existing layout where it differs. Phase goal — Make step lifetime and transaction ownership visible in the type system.

## Required evidence

Compile two temporary consumers side by side with version-correct imports. Check no accidental v1 types cross a v2 boundary and list tag prefixes for each module.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/106.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

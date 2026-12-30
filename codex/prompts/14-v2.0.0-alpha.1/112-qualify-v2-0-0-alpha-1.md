# 112 · Qualify v2.0.0-alpha.1

Milestone v2.0.0-alpha.1 · Scoped v2 API · 8/8 · Effort high · Requires 111

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/14-v2.0.0-alpha.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 112.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v2.0.0-alpha.1.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include v2 development line, docs/v2, migration, testdata/v1. Follow the existing layout where it differs. Phase goal — Make step lifetime and transaction ownership visible in the type system.

## Required evidence

v1 users retain a supported path while an isolated /v2 consumer compiles and demonstrates narrower capabilities. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/112.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

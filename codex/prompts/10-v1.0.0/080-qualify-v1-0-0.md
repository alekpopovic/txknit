# 080 · Qualify v1.0.0

Milestone v1.0.0 · Stable PostgreSQL API · 8/8 · Effort high · Requires 079

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/10-v1.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 080.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v1.0.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include docs/v1, testdata/api, .github/workflows, CHANGELOG.md. Follow the existing layout where it differs. Phase goal — Freeze a documented contract that downstream Go applications can rely on.

## Required evidence

Public API, examples, integration evidence, licensing decision and recovery instructions are reviewed before a v1 candidate. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/080.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

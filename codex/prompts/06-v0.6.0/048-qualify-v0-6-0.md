# 048 · Qualify v0.6.0

Milestone v0.6.0 · Savepoints · 8/8 · Effort high · Requires 047

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/06-v0.6.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 048.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v0.6.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include savepoint.go, scope.go, adapters, integration/savepoints. Follow the existing layout where it differs. Phase goal — Support local recovery inside one parent transaction.

## Required evidence

Nested rollback correctly restores the key store, preserves parent ownership and cannot mask cleanup failures. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/048.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

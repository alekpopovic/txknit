# 091 · Deadlock mapping

Milestone v1.2.0 · MySQL adapter · 3/8 · Effort high · Requires 090

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/12-v1.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 091.

## Deliverable

Classify driver code 1213 separately from 1205 and duplicate key 1062. Treat a lock wait timeout as potentially statement-only until a full abort is established.

Likely locations for this phase include adapters/mysql, integration/mysql, docs/mysql.md. Follow the existing layout where it differs. Phase goal — Add a carefully bounded MySQL InnoDB profile.

## Required evidence

Force contention on disposable rows. No statement-level retry occurs and no partial write escapes after a timeout.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/091.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.

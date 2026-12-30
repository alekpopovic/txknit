# TxKnit development contract

Build an idiomatic Go library for named, ordered operations sharing one database transaction. The proposed module is github.com/alekpopovic/txknit. Prefer an actual established repository path over this default. Use package txknit. Project-facing documentation, errors and identifiers are English. Respond to the maintainer in their language.

## Execution loop

1. Read docs/CONTRACT.md, docs/FAILURES.md, docs/VERIFY.md and the active phase. Inspect git status, applicable instructions and the previous evidence. Work from the first incomplete prompt via python3 tools/txkit.py next. If given a future task, report the missing predecessor before implementing it.
2. Work in the current checkout. Preserve existing work and brand assets. Do not reset changes, access production services, publish, push, tag, install global dependencies or change remote settings as part of a prompt. No automatic Git commits. Never use real user data or credentials in test fixtures.
3. Implement the requested scope and a focused regression. If already satisfied, reproduce the acceptance case and record evidence. Do not implement later features to satisfy an earlier test. Keep core standard-library only. Optional drivers and integrations live in isolated modules. No external queue or cache is required.
4. Run the required checks. Record actual observations, including missing dependencies and untested cases. Do not invent logs or benchmark values. Any unmet required criterion leaves the task blocked. Do not edit the manifest or weaken a gate to advance.
5. Write exactly one UTF-8 JSON file at codex/evidence/NNN.json. Create the directory if needed. Use the three-digit string ID. On retry, update the same blocked file. Never edit old completed records to account for later file moves. The CLI syncs after exit. In a standalone app session run sync after writing. Do not run the runner from within a task.
6. A phase gate reviews all seven preceding records and writes docs/releases/vVERSION.md, listed under files. A gate can prepare a candidate only. Stop after a gate so the maintainer can review.

## Record shape

The following is an illustrative blocked record. Replace all example text with actual information.

```json
{
  "id": "001",
  "status": "blocked",
  "summary": "The minimum Go toolchain still needs to be installed.",
  "files": [],
  "checks": [{"command":"go version","result":"fail","observed":"Go toolchain unavailable"}],
  "risk": "Cannot verify external module consumption."
}
```

A done record requires at least one existing project-relative output file and one observed passing command. Use result pass for successful checks, fail for failures and blocked for missing prerequisites. Record final reruns after fixes. In risk, include residual limitations or the explicit statement that none are known. Avoid secrets and unrelated machine paths. Include a brief technical decision rationale when relevant.

## Review invariants

- No operation after failure, no released tentative values, no automatic replay of an ambiguous commit, no transaction-control methods exposed by the normal query interface.
- Enforce database and adapter capabilities explicitly. No silent downgrades. No user data in default telemetry. No durable external side effects from a retryable callback.
- Use a unique disposable schema/database per integration run. Teardown only resources created by that run. Avoid production defaults.
- Match exported docs and examples to implemented behavior. Treat API sketches as proposals until tested. When a design decision changes, record the rationale, customer impact and tests in docs/decisions/.

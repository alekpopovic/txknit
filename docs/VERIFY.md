# Verification contract

Use Go versions verified at execution time. Run in each affected module. A root ./... does not cover nested modules. Before initial publication, use an explicit local workspace and temporary consumer module replacements for unreleased dependencies. Test clean release candidates against a private local file proxy when no published versions exist.

```sh
go version
go env GOMOD GOWORK
go vet ./...
go test -count=1 ./...
go test -race -count=1 ./...
git diff --check
```

Select additional relevant commands after discovering actual test names. Document the exact focused test, fuzz target, benchmark or integration target that ran. Fuzz one package and one target per command. Keep deterministic seeds. Run race jobs on supported hosts with the necessary C toolchain. For documentation changes validate links, visible claims and any examples. If a required tool is unavailable, leave its task blocked.

## Release evidence

- Report version, module paths, toolchain, OS, architecture, database versions and revision or reproducible tree description.
- Include exact command, result, observation and test count. Skips do not qualify a required lane. Include at least one negative scenario per feature.
- Keep test databases disposable and unrelated to production. Use bounded contexts, barrier synchronization and independent post-commit reads. Check that teardown released resources. Do not store DSNs.
- For benchmarks compare direct, no-op and instrumented paths under identical settings. Capture raw data, sample count and variance. Set budgets only after obtaining a baseline.
- For each milestone report scope, known gaps, migration, rollback, residual risk and hold/ready decision. Ready here means ready for review.
- Publication is outside the runner. Do not add badges claiming release, coverage, performance or community adoption without actual evidence.

## Reference links

- [Ecto.Multi semantics](https://hexdocs.pm/ecto/Ecto.Multi.html)
- [Go transactions](https://go.dev/doc/database/execute-transactions)
- [Go module paths](https://go.dev/ref/mod#major-version-suffixes)
- [pgx v5](https://pkg.go.dev/github.com/jackc/pgx/v5)
- [PostgreSQL serialization failures](https://www.postgresql.org/docs/current/mvcc-serialization-failure-handling.html)
- [GitHub social previews](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)

Confirm the current provider and driver documentation before implementing each integration.

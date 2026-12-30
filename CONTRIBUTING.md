# Contributing

Review the current milestone and open a focused proposal before changing public behavior. Include the Go version, adapter, relevant database version and minimal example. Remove credentials, customer records and raw production SQL. Use private reporting for sensitive findings.

Keep each change limited to a single behavior. Add a regression test covering the failure path and include the relevant commands from [verification](docs/VERIFY.md). Document any public API, compatibility, performance or migration impact. Do not expose raw SQL or arguments through default logs. The development tracker is optional for outside contributors.

# AGENTS.md

Customers copy these examples, and the `bktest` and test collector READMEs link to them. The team also tests Test Engine Client and test collector releases with this pipeline.

Customers copy config, not tests. Keep steps, collector config, and manifests minimal and idiomatic, and keep tests small and plain.

- Every example step in `.buildkite/pipeline.yml` must work when pasted. Show it exactly in its example's README, and change both together. Link any pool worker template. List repository-specific directories, paths, location prefixes, and the `BKTEST_VERSION` default in the README's "What to change" section.
- Start from the closest example and follow the [README template](docs/example-readme-template.md). Use the [RSpec README](rspec/README.md) as a model. Use `requirements.txt` for Python and `"private": true` in `package.json`.
- Put the simplest setup in `<runner>/`. Use built-in upload when `bktest` reads the runner's results, and put the separate test collector setup in `<runner>-collector/`. Use `<runner>-otel/` for OpenTelemetry variants and `<runner>-<feature>/` for other variants. When a test collector is the simplest setup, use `<runner>/` for it.
- Give each quick start a tiny source file and two small test files. Include a nested scope and a skip where they fit the runner. Say why the skipped test can't run yet.
- Give each example its own corner of a shared kite world, and name tests for kite-world behavior, not CI.
- Run steps that use `bktest` through the pinned Tests Buildkite plugin, with `client-version: "${BKTEST_VERSION:-3.7.0}"` so release builds can override the client.
- Keep release overrides, verification, and debug output in `.buildkite/`.
- Every example uploads to the shared `bktest-examples` suite, where tests with the same scope and name merge. Give each test a name no other example uses.
- Keep the pipeline green: no `soft_fail`, random tests, or tests that fail every attempt. Tests that should stay failed belong in `.buildkite/failures.yml`.
- After changing an example, the Test Engine Client, or a collector, create an API or UI build with `VERIFY_RESULTS=true` and read **Verify Test Engine results**. For Test Engine Client releases, also run the failure demo without `VERIFY_RESULTS`. Change `.buildkite/expected-results.json` only for intended changes. See the [maintainer guide](.buildkite/README.md).

## Voice

Write like the Buildkite docs: US English, sentence-case headings, serial commas, active voice, and one idea per sentence. Contractions are fine; avoid "we" and "our". Capitalize product names (Test Engine, Test Engine Client, Tests Buildkite plugin), keep feature names lowercase, and put commands such as `bktest` in code.

Say what the reader does and what happens, not how the tool works inside.

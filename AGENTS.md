# AGENTS.md

Customers copy these examples, and the bktest and test collector READMEs link to them. The team also tests bktest and test collector releases with this pipeline.

Customers copy config, not tests. Keep steps, collector config, and manifests minimal and idiomatic, and keep tests small and plain.

- Every step in `.buildkite/pipeline.yml` must work when pasted. Show it exactly in its example's README, and change both together. List repository-specific directories, paths, location prefixes, and the `BKTEST_VERSION` default in the README's "What to change" section.
- Start from the closest example and follow the [README template](docs/example-readme-template.md). Use `requirements.txt` for Python and `"private": true` in `package.json`.
- Name the simplest setup `<runner>/`: the Tests Buildkite plugin's built-in upload when bktest reads the runner's results, otherwise a test collector. Name variants `-collector`, `-otel`, or `-<feature>`, and keep OpenTelemetry in `-otel` examples.
- Run test steps through the pinned Tests plugin, with `client-version: "${BKTEST_VERSION:-3.7.0}"` so release builds can override the client.
- Keep harness flags, release overrides, verification, and debug output in `.buildkite/`.
- Every example uploads to the shared `bktest-examples` suite, where tests with the same scope and name merge. Give each test a name no other example uses.
- Keep the pipeline green: no `soft_fail`, random tests, or tests that fail every attempt. Tests that should stay failed belong in `.buildkite/failures.yml`.
- After changing an example, bktest, or a collector, create an API or UI build with `VERIFY_RESULTS=true` and read **Verify Test Engine results**. Change `.buildkite/expected-results.json` only for intended changes. See [.buildkite/README.md](.buildkite/README.md).

## Voice

Write like the Buildkite docs: US English, sentence-case headings, serial commas, active voice, and one idea per sentence. Contractions are fine; avoid "we" and "our". Capitalize product names (Test Engine, Test Engine Client, Tests Buildkite plugin), keep feature names lowercase, and put commands such as `bktest` in code.

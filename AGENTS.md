# AGENTS.md

Customers copy these examples, the Buildkite docs link to them, and Matt uses the pipeline to test bktest and test collector releases.

Customers copy config, not tests. Keep steps, collector config, and manifests minimal and idiomatic, and use small, plain tests.

- Keep every step in `.buildkite/pipeline.yml` ready to paste. Show each step verbatim in its example's README and update both together. The `cd` is for this repo; use a location prefix when tests run in a subdirectory.
- Start from the closest example and follow the [README template](docs/example-readme-template.md). Use `requirements.txt` for Python and `"private": true` in `package.json`.
- Use `<runner>/` for the simplest setup: the Tests Buildkite plugin with built-in upload when it supports the runner's result format, otherwise a collector. Name variants `-collector`, `-otel`, or `-<feature>`. Keep OpenTelemetry in `-otel` examples.
- Keep harness flags, release overrides, verification, and debug output in `.buildkite/`. Use the pinned Tests plugin and set `client-version: "${BKTEST_VERSION:-3.7.0}"` when it installs `bktest` so release builds can override the pin.
- Upload examples to the shared `bktest-examples` suite. Keep test names and scopes unique across examples so their results don't merge. The failure demo uses `bktest-examples-failures`.
- Keep `.buildkite/pipeline.yml` green. Never add `soft_fail`, random tests, or tests that fail every attempt. Use `.buildkite/failures.yml` for tests that are meant to stay failed after retries.
- After changing an example or bumping the Test Engine Client or a collector, create a Buildkite API or UI build with `VERIFY_RESULTS=true` and read **Verify Test Engine results**. Update `.buildkite/expected-results.json` only for intended result changes. See [.buildkite/README.md](.buildkite/README.md).

## Voice

Use US English, sentence-case headings, serial commas, and "and" instead of "&". Write in active voice, one idea per sentence. Contractions are fine; avoid “we” and “our” in reference text. Capitalize product names (Test Engine, Test Engine Client, Tests Buildkite plugin), lowercase feature names, and format commands such as `bktest` as code.

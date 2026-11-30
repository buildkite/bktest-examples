# Buildkite Test Engine examples

[![Build status](https://badge.buildkite.com/a8ccba369ce3e20a00a424e4989224fc5f45f0a4fc00db39e6.svg?branch=main)](https://buildkite.com/buildkite/bktest-examples)

Split tests and collect results with [Buildkite Test Engine](https://buildkite.com/docs/test-engine).

👉 [See the examples in action](https://buildkite.com/buildkite/bktest-examples) or browse [the pipeline steps](.buildkite/pipeline.yml).

## Choose an example

| Runner | Start here | Test collector | OpenTelemetry | More |
| --- | --- | --- | --- | --- |
| RSpec | [Quick start](rspec/) | [Ruby](rspec-collector/) | [RSpec OpenTelemetry](rspec-otel/) | [Pool](rspec-collector/#test-scheduler-pool) |
| Minitest | [Minitest](minitest/) | [Ruby](minitest/) | — | — |
| Cucumber | [Quick start](cucumber/) | [Ruby](cucumber-collector/) | — | — |
| Jest | [Quick start](jest/) | [JavaScript](jest-collector/) | [Jest OpenTelemetry](jest-otel/) | [Pool](jest-collector/#test-scheduler-pool) |
| Playwright | [Quick start](playwright/) | [JavaScript](playwright-collector/) | [Playwright OpenTelemetry](playwright-otel/) | [Pool](playwright-collector/#test-scheduler-pool) |
| Cypress | [Cypress](cypress/) | [JavaScript](cypress/) | — | — |
| Mocha | [Mocha](mocha/) | [JavaScript](mocha/) | — | — |
| Vitest | [Quick start](vitest/) | [JavaScript](vitest-collector/) | [Vitest OpenTelemetry](vitest-otel/) | — |
| pytest | [Quick start](pytest/) | [Python](pytest-collector/) | [pytest OpenTelemetry](pytest-otel/) | [Pools](pytest-collector/#test-scheduler-pools), [tag filters](pytest-tag-filters/) |
| XCTest / XCUITest | [SwiftPM](swift-xctest/) | [Swift](swift-xctest/) | [Xcode UI tests](swift-xcuitest/) | — |
| Android JVM / JUnit | [Android](android/) | [Android](android/) | — | — |
| Kotlin and Java / JUnit | [Gradle JVM](gradle-jvm/) | [Gradle](gradle-jvm/) | — | — |
| Go test | [Quick start](go/) | — | — | — |
| Rust / nextest | [Quick start](rust/) | — | — | — |

## How it works

- The Tests Buildkite plugin installs `bktest`, requests an OIDC token, and creates the test suite if it doesn't exist.
- `bktest` splits tests across jobs and can retry failures.
- Either `bktest` or a test collector uploads the results. Use [one upload method](docs/example-notes.md#one-upload-method) per test run.
- [Test Scheduler pools](docs/test-scheduler-pools.md) hand out tests in batches while jobs run.

## Use an example

Open its README, copy the pipeline step, and follow **What to change**.

**Maintainers:** See the [maintainer guide](.buildkite/README.md) for release testing and verification.

The [failure demo pipeline](https://buildkite.com/buildkite/bktest-examples-failures) runs [failures.yml](.buildkite/failures.yml) to show retries and flaky test detection.

## Security

Report vulnerabilities as described in [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE).

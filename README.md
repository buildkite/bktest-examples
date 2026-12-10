# Buildkite Test Engine examples

[![Build status](https://badge.buildkite.com/a8ccba369ce3e20a00a424e4989224fc5f45f0a4fc00db39e6.svg?branch=main)](https://buildkite.com/buildkite/bktest-examples)

Split tests and collect results with [Buildkite Test Engine](https://buildkite.com/docs/pipelines/configure/tests).

[See the examples in action](https://buildkite.com/buildkite/bktest-examples) or browse [the pipeline steps](.buildkite/pipeline.yml).

## Choose an example

| Runner | Start here | Test collector | OpenTelemetry | More |
| --- | --- | --- | --- | --- |
| RSpec | [RSpec](rspec/) | [Ruby](rspec-collector/) | [RSpec OpenTelemetry](rspec-otel/) | [Pool](rspec-collector/#test-scheduler-pool) |
| Minitest | [Minitest](minitest/) | Included | — | — |
| Cucumber | [Cucumber](cucumber/) | [Ruby](cucumber-collector/) | — | — |
| Jest | [Jest](jest/) | [JavaScript](jest-collector/) | [Jest OpenTelemetry](jest-otel/) | [Pool](jest/#test-scheduler-pool), [collector pool](jest-collector/#test-scheduler-pool) |
| Playwright | [Playwright](playwright/) | [JavaScript](playwright-collector/) | [Playwright OpenTelemetry](playwright-otel/) | [Pool](playwright/#test-scheduler-pool), [collector pool](playwright-collector/#test-scheduler-pool) |
| Cypress | [Cypress](cypress/) | Included | — | — |
| Mocha | [Mocha](mocha/) | Included | — | — |
| Vitest | [Vitest](vitest/) | [JavaScript](vitest-collector/) | [Vitest OpenTelemetry](vitest-otel/) | — |
| pytest | [pytest](pytest/) | [Python](pytest-collector/) | [pytest OpenTelemetry](pytest-otel/) | [Pool](pytest/#test-scheduler-pool), [collector pools](pytest-collector/#test-scheduler-pools), [tag filters](pytest-tag-filters/) |
| XCTest | [SwiftPM XCTest](swift-xctest/) | Included | — | — |
| XCUITest | [XCUITest](swift-xcuitest/) | Included | Included | — |
| Android JVM / JUnit | [Android](android/) | Included | — | — |
| Kotlin and Java / JUnit | [Gradle JVM](gradle-jvm/) | Included | — | — |
| Go test | [Go test](go/) | — | — | — |
| Rust / nextest | [nextest](rust/) | — | — | — |

## How it works

- The [Tests Buildkite plugin](https://github.com/buildkite-plugins/tests-buildkite-plugin) installs [`bktest`](https://github.com/buildkite/bktest), requests an OIDC token, and creates the test suite if it doesn't exist.
- `bktest` splits tests across jobs and can retry failures.
- Either `bktest` or a test collector uploads the results. Use [one upload method](docs/example-notes.md#one-upload-method) per test run.
- [Test Scheduler pools](docs/test-scheduler-pools.md) hand out tests in batches while jobs run.

## Use an example

Open its README, copy the pipeline step, and follow **What to change**. Results go to a suite named after your pipeline by default.

**Maintainers:** See the [maintainer guide](.buildkite/README.md) to test releases or [add an example](.buildkite/README.md#add-an-example).

The [failure demo pipeline](https://buildkite.com/buildkite/bktest-examples-failures) runs [failures.yml](.buildkite/failures.yml) to show retries and flaky test detection.

## Security

Report vulnerabilities as described in [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE).

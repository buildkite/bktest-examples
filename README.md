# Buildkite Test Engine examples

[![Build status](https://badge.buildkite.com/a8ccba369ce3e20a00a424e4989224fc5f45f0a4fc00db39e6.svg?branch=main)](https://buildkite.com/buildkite/bktest-examples)

Examples of collecting test results and splitting tests with [Test Engine](https://buildkite.com/docs/test-engine) and the [Test Engine Client (bktest)](https://buildkite.com/docs/pipelines/configure/tests/bktec/installing-and-using-the-client). Every example runs in the [public pipeline](https://buildkite.com/buildkite/bktest-examples), and its steps are in [pipeline.yml](./.buildkite/pipeline.yml).

## Choose an example

| Runner | Example | What it shows |
| --- | --- | --- |
| RSpec | [Test collector](./rspec/README.md) · [OpenTelemetry](./rspec-otel/README.md) | Parallel jobs and `pool run` with a persistent runner; collector-configured OpenTelemetry with Active Record spans |
| Minitest | [Test collector](./ruby-minitest/README.md) | Custom runner that splits test files |
| Cucumber | [Test collector](./cucumber/README.md) | Parallel jobs |
| Jest | [Test collector](./jest/README.md) · [OpenTelemetry](./jest-otel/README.md) | Parallel jobs, retries, and `pool run` with a fresh process per batch; fetch spans |
| Playwright | [Test collector](./playwright/README.md) · [OpenTelemetry](./playwright-otel/README.md) | Parallel jobs and `pool run` with a fresh process per batch; step, action, and assertion spans |
| Cypress | [Test collector](./cypress/README.md) | Parallel jobs in the Cypress Docker image |
| Mocha | [Test collector](./mocha/README.md) | Custom runner that splits test files |
| Vitest | [Test collector (5)](./vitest/README.md) · [Test collector (4)](./vitest-4/README.md) · [OpenTelemetry](./vitest-otel/README.md) | bktest with the collector's reporters; fetch spans |
| pytest | [Test collector](./pytest/README.md) · [OpenTelemetry](./pytest-otel/README.md) · [Tag filters](./pytest-tag-filters/README.md) | xdist, both `pool run` modes, and tag filters; collector-configured OpenTelemetry with SQLite spans |
| XCTest / XCUITest | [SwiftPM test collector](./swift-xctest/README.md) · [Xcode OpenTelemetry](./swift-xcuitest/README.md) | SwiftPM on Linux without bktest; build once and split classes across Macs |
| Android JVM / JUnit | [Test collector](./android/README.md) | Gradle class discovery and a custom runner |
| Kotlin and Java / JUnit, Kotest | [Test collector](./gradle-jvm/README.md) | Kotlin DSL and Groovy DSL builds, Gradle class discovery, and a custom runner |
| Go test | [bktest upload](./go/README.md) | Parallel jobs with gotestsum |
| Rust / nextest | [bktest upload](./rust/README.md) | Custom runner that splits test binaries and tags JUnit selectors |

## Adapt a step

Copy the example's step from [pipeline.yml](./.buildkite/pipeline.yml), then:

1. Results go to the suite named after your pipeline. To use another suite, set `suite-slug` and add your pipeline to the suite's [OIDC policy](https://buildkite.com/docs/pipelines/configure/tests/test-collection/oidc).
1. Match `cd`, the mise plugin's `dir`, and repository-relative paths to your layout. Set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the test directory if it isn't the repository root.
1. Use `oidc-lifetime` if your organization has a lower [OIDC token lifetime limit](./docs/example-notes.md#oidc-token-lifetime).

> [!IMPORTANT]
> Use one result upload method per test run. When a test collector uploads results, keep `upload-results: false` to avoid duplicate test executions. The Go and Rust examples use bktest's built-in upload instead.

### Adapt a Test Scheduler pool

1. Copy the planning step and its worker template. Match the client version (`3.7.0` or later) and discovery settings in both.
1. Point `--pipeline-upload` to the template relative to the planner's working directory. Keep the suite, pool ID, and fallback variables in the template.
1. Keep the `unset` commands. See [Test Scheduler pools](./docs/example-notes.md#test-scheduler-pools) for why they’re needed. The example sets `--pool-lease-max-attempts 2` to demonstrate multiple leases; omit it to use the server default.

## Failure demo

The [failure demo pipeline](https://buildkite.com/buildkite/bktest-examples-failures) runs [failures.yml](./.buildkite/failures.yml). Its builds fail on purpose: the RSpec fixtures demonstrate bktest retries and Test Engine flaky detection. The examples pipeline should stay green.

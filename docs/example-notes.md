# Test Engine example notes

## OpenTelemetry

OpenTelemetry collection is experimental. Child spans count toward your plan's [trace ingestion limits](https://buildkite.com/pricing/feature-comparison). Review what your instrumentation records, since spans can include URLs or database statements.

Set `BUILDKITE_TESTS_OTLP_RELAY` to send the collector's spans through the Test Engine Client. The relay forwards spans to Test Engine and refreshes its upload token. `BUILDKITE_TESTS_OTLP_RELAY_BATCHING` sends spans in fewer requests. See [Relay OpenTelemetry traces](https://github.com/buildkite/bktest/tree/v3.7.0#relay-opentelemetry-traces).

Use one upload method per test run. When a collector uploads results, set `upload-results: false` on the Tests Buildkite plugin. The client can still read runner results for retries without uploading them again.

## Test Scheduler pools

Copy the planner step and its worker template. The planner discovers tests and uploads worker steps. Each worker requests batches from the pool. Workers can start a new test process for each batch or keep a process running if the runner supports it.

- Use the same Test Engine Client version (3.7.0 or later) and discovery settings in both jobs. Keep the worker template path relative to the planner's working directory.
- Keep `$BUILDKITE_TEST_ENGINE_SUITE_SLUG` in the worker template so it inherits the planner's suite. Keep the pool ID and fallback flag so workers can run if planning falls back to a local split.
- Keep the commands that unset `BUILDKITE_TEST_ENGINE_API_ACCESS_TOKEN` in the planner and workers. The client then requests a token with the job identity claims Test Scheduler needs. In fresh-process workers, also keep the command that unsets `BUILDKITE_ANALYTICS_TOKEN` so the collector uses the client's upload token.

## OIDC token lifetime

The Tests Buildkite plugin requests a two-hour token before your commands run and doesn't refresh it. If your organization has a lower [OIDC lifetime limit](https://buildkite.com/docs/platform/limits#platform-and-organization-level-limits), set `oidc-lifetime` in seconds within that limit. The token must last through setup, tests, and upload. An upload can fail after expiry even if the job passes.

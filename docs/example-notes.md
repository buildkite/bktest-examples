# Example notes

These notes apply to several examples.

## OpenTelemetry

OpenTelemetry support is experimental. Child spans count toward your plan's [trace ingestion limits](https://buildkite.com/pricing/feature-comparison) and can include URLs and database statements, so check what your instrumentation records.

Set `BUILDKITE_TESTS_OTLP_RELAY: "true"` to send spans through the Test Engine Client, which forwards them to Test Engine and refreshes the upload token. `BUILDKITE_TESTS_OTLP_RELAY_BATCHING: "true"` sends fewer, larger requests. See [Relay OpenTelemetry traces](https://github.com/buildkite/bktest/tree/v3.7.0#relay-opentelemetry-traces).

## One upload method

Upload each test run once. When a test collector uploads the results, set `upload-results: false` on the Tests Buildkite plugin. The client still reads the results to retry failed tests.

## Test Scheduler pools

A planner step discovers tests and uploads workers from a template. Each worker takes batches from the pool until none are left.

- Use Test Engine Client 3.7.0 or later, with the same version and discovery settings in the planner and workers.
- Keep the template path relative to the planner's working directory.
- Keep `$BUILDKITE_TEST_ENGINE_SUITE_SLUG`, the pool ID, and the fallback flag in the template. The flag lets workers run their share of tests if planning falls back to a local split.
- Unset `BUILDKITE_TEST_ENGINE_API_ACCESS_TOKEN` so `bktest` requests a token with the job claims Test Scheduler needs.
- Fresh-process workers unset `BUILDKITE_ANALYTICS_TOKEN` so `bktest` gives the collector its own upload token. Persistent-runner workers keep the variable because their collector uses it to upload results.

## OIDC token lifetime

The Tests Buildkite plugin requests a two-hour OIDC token before your commands run, and doesn't refresh it. If your organization [caps tokens lower](https://buildkite.com/docs/platform/limits#platform-and-organization-level-limits), set `oidc-lifetime` to a number of seconds within the cap, or the job fails before tests run. An upload after the token expires fails, even if the job passes.

# Example notes

These notes apply to several examples. The Tests Buildkite plugin needs `curl`, `jq`, and `sha256sum` or `shasum` on the agent.

## mise

If your step uses the mise plugin, put a `mise.toml` in the directory set by `dir`. Use the example's `mise.toml` as a starting point. At the repository root, list the plugin without options: `- mise#v1.1.6`.

## Test suite

By default, results go to a suite named after your pipeline, which the plugin tries to create if it doesn't exist. The plugin also sets `BUILDKITE_ANALYTICS_TOKEN` for that suite, so test collectors upload there too. To use another suite, such as one your collector already uploads to, set `suite-slug` and add your pipeline to the suite's [OIDC policy](https://buildkite.com/docs/pipelines/configure/tests/test-collection/oidc) with the `read_suites`, `write_uploads`, `read_test_plan`, and `write_test_plan` scopes.

Check the suite after your first build. If the suite API rejects creation, the plugin shows a warning and continues. Upload errors from `bktest` don't fail the job.

## OpenTelemetry

OpenTelemetry support is experimental. Child spans count toward your plan's [trace ingestion limits](https://buildkite.com/pricing/feature-comparison). They can include URLs and database statements, so check what your instrumentation records.

Set `BUILDKITE_TESTS_OTLP_RELAY: "true"` to send spans through the Test Engine Client, which forwards them to Test Engine and refreshes the upload token. `BUILDKITE_TESTS_OTLP_RELAY_BATCHING: "true"` sends fewer, larger requests. See [Relay OpenTelemetry traces](https://github.com/buildkite/bktest/tree/v3.7.0#relay-opentelemetry-traces).

## One upload method

Upload each test run once. When a test collector uploads the results, set `upload-results: false` on the Tests Buildkite plugin. With `retry-count`, the client also reads the results to retry failed tests.

## Test Scheduler pools

A planner step discovers tests and uploads workers from a template. Each worker takes batches from the pool until none are left.

- Use Test Engine Client 3.7.0 or later, or 3.9.0 or later for Vitest, with the same version and discovery settings in the planner and workers.
- Keep the template path relative to the planner's working directory.
- Keep `$BUILDKITE_TEST_ENGINE_SUITE_SLUG`, the pool ID, and the fallback flag in the template.
- Keep the `unset` commands. Test Scheduler needs a token with job claims, which the client requests when the plugin's token is unset.

## OIDC token lifetime

The Tests Buildkite plugin requests a two-hour OIDC token before your commands run, and doesn't refresh it. If your organization [caps tokens lower](https://buildkite.com/docs/platform/limits#platform-and-organization-level-limits), set `oidc-lifetime` to a number of seconds within the cap, or the job fails before tests run. An upload after the token expires fails, even if the job passes.

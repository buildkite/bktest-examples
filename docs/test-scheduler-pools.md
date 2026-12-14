# Adapt a Test Scheduler pool

Copy the planning step and its worker template, then [adapt both](example-notes.md). Set `suite-slug` in the planner only; keep `$BUILDKITE_TEST_ENGINE_SUITE_SLUG` in the template so it inherits the planner's suite at upload.

Use the same bktest version for both: 3.7.0 or later, or 3.9.0 or later for Vitest. In your pipeline, replace `${BKTEST_VERSION:-<version>}` in both the planner and the template with the same literal version. Without `BKTEST_VERSION`, each step uses the version after `:-`: 3.7.0, or 3.9.0 for Vitest. This repository uses that variable to test other releases across the whole pipeline.

Keep the planner's `--pipeline-upload` path relative to its working directory, and match discovery settings such as the test file pattern and location prefix in both jobs. Keep both the pool ID and the fallback flag in the template so workers can still run when planning falls back to a local split. Remove `--pool-lease-max-attempts 2` from the planner: the examples set a low cap to demonstrate multiple leases on tiny suites, but your pool can use the server default.

Keep `unset BUILDKITE_TEST_ENGINE_API_ACCESS_TOKEN` in the planner and workers. Scheduler requests need a token with job identity claims, which bktest requests but the plugin doesn't.

Keep the `BUILDKITE_ANALYTICS_TOKEN` unset in the fresh-process workers too. This lets bktest pass its own OIDC upload token to the collector instead of reusing the plugin's token.

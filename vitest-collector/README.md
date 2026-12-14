# Vitest test collector

Run Vitest in one job or split tests across parallel jobs, and send results to Test Engine with the JavaScript test collector. See also the [quick start](../vitest/) and [OpenTelemetry](../vitest-otel/) setups.

## How it works

This example:

- Runs Vitest with `bktest run` in one job. Add `parallelism` to split tests across jobs.
- Uploads results through the test collector. Install the packages in [package.json](package.json). Keep the collector reporter, the JSON reporter, and `includeTaskLocation` in [vitest.config.js](vitest.config.js).

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":vitest: Vitest (test collector)"
  key: vitest-collector
  commands:
    - cd vitest-collector
    - npm ci
    - bktest run
  env:
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: vitest-collector
  plugins:
    - tests#v1.3.0:
        test-runner: vitest
        # CLI --reporter replaces configured reporters; keep the collector.
        test-cmd: "npx vitest run {{testExamples}} --outputFile {{resultPath}}"
        retry-cmd: "npx vitest run {{testExamples}} --testNamePattern '{{testNamePattern}}' --outputFile {{resultPath}}"
        result-path: tmp/vitest-results.json
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: vitest-collector
```

### Test Scheduler pool

For Test Scheduler, copy `Plan Vitest pool` and [pool-workers.yml](./pool-workers.yml), then [adapt the pair](../docs/test-scheduler-pools.md). `bktest pool run` starts a fresh Vitest process for each batch. Vitest pools need Test Engine Client 3.9.0 or later.

```yaml
- label: ":vitest: Plan Vitest pool"
  key: vitest-pool-plan
  commands:
    - cd vitest-collector
    - unset BUILDKITE_TEST_ENGINE_API_ACCESS_TOKEN
    - bktest pool plan --pool-lease-max-attempts 1 --pipeline-upload pool-workers.yml
  env:
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: vitest-collector
  plugins:
    - tests#v1.3.0:
        test-runner: vitest
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.9.0}"
```

### What to change

- **Directory:** change `cd vitest-collector` and the mise plugin's `dir` to the directory with your `package.json`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin. Keep `--pipeline-upload` relative to that directory.
- **Without mise:** remove the mise plugin and install Node.js on the agent.
- **Test files:** set `test-file-pattern` to match only your Vitest tests. By default, `bktest` can also pick up `*.spec.*` and `*.test.*` files from other runners, such as Jest or Playwright tests. Vitest can run those files, or fail if its config excludes all of them.
- **Pool worker template:** change the same directory and location prefix in [pool-workers.yml](pool-workers.yml).
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the test working directory relative to the repository root, or omit it at the root.
- **Reporters:** keep `test-cmd` and `retry-cmd`. The default commands pass `--reporter` flags, which replace the collector reporter.
- **Results:** to move the JSON report, change `result-path` in the step and `outputFile` in [vitest.config.js](vitest.config.js) for local runs.
- **Upload method:** keep `upload-results: false` to avoid uploading results twice.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`, or `"3.9.0"` for the pool steps. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Node.js from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
npm ci
npm test
```

# Vitest OpenTelemetry

Send Vitest results to Test Engine as OpenTelemetry spans, including a child span for a `fetch` request. See also the [quick start](../vitest/) and [test collector](../vitest-collector/) setups.

## How it works

This example:

- Runs Vitest in one job with `bktest run` and reads the JSON results for muting. This step doesn't retry failed tests.
- Sends spans through the [OpenTelemetry relay](../docs/example-notes.md#opentelemetry) with the JavaScript test collector. Use Node.js 22.15 or later and install the packages in [package.json](package.json). Keep the OpenTelemetry setup, the collector reporter, and the JSON reporter in [vitest.config.js](vitest.config.js).

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":vitest: Vitest (OpenTelemetry)"
  key: vitest-otel
  commands:
    - cd vitest-otel
    - npm ci
    - bktest run
  env:
    BUILDKITE_TESTS_OTLP_RELAY: "true"
    BUILDKITE_TESTS_OTLP_RELAY_BATCHING: "true"
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: vitest-otel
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
        dir: vitest-otel
```

### What to change

- **Directory:** change `cd vitest-otel` and the mise plugin's `dir` to the directory with your `package.json`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin.
- **Without mise:** remove the mise plugin and install Node.js on the agent.
- **Test files:** set `test-file-pattern` to match only your Vitest tests. By default, `bktest` can also pick up `*.spec.*` and `*.test.*` files from other runners, such as Jest or Playwright tests. Vitest can run those files, or fail if its config excludes all of them.
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the test working directory relative to the repository root, or omit it at the root.
- **Reporters:** keep `test-cmd` and `retry-cmd`. The default commands pass `--reporter` flags, which replace the collector reporter.
- **Results:** to move the JSON report, change `result-path` in the step and `outputFile` in [vitest.config.js](vitest.config.js) for local runs.
- **Upload method:** keep `upload-results: false` to avoid uploading results twice.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Node.js from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
npm ci
npm test
```

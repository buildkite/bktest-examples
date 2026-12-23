# Jest OpenTelemetry

Send Jest results to Test Engine as OpenTelemetry spans, including a child span for a `fetch` request. See also the [quick start](../jest/) and [test collector](../jest-collector/) setups.

## How it works

This example:

- Runs Jest in one job with `bktest run` and reads the JSON results for muting. This step doesn't retry failed tests.
- Records spans in Jest workers and sends them through the [OpenTelemetry relay](../docs/example-notes.md#opentelemetry). On Node.js 22.15 or later, install the packages in [package.json](package.json) and keep the `runtime` and reporter settings in [jest.config.js](jest.config.js).

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":jest: Jest (OpenTelemetry)"
  key: jest-otel
  commands:
    - cd jest-otel
    - npm ci
    - bash ../.buildkite/verify-jest-inputs.sh run
  env:
    BUILDKITE_TESTS_OTLP_RELAY: "true"
    BUILDKITE_TESTS_OTLP_RELAY_BATCHING: "true"
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: jest-otel
  plugins:
    - tests#v1.3.0:
        test-runner: jest
        result-path: jest-result.json
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: jest-otel
```

### What to change

- **Directory:** change `cd jest-otel` and the mise plugin's `dir` to the directory with your `package.json`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin.
- **Without mise:** remove the mise plugin and install Node.js on the agent.
- **Test files:** set `test-file-pattern` to match only your Jest tests. By default, `bktest` can also pick up `*.spec.*` and `*.test.*` files from other runners, such as Playwright or Vitest tests. A job given only files your Jest config excludes fails with `No tests found`.
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the test working directory relative to the repository root, or omit it at the root.
- **Results:** change `result-path` to write the Jest report to a different path. Jest doesn't create the directory, so use one that exists or run `mkdir -p` first.
- **Upload method:** keep `upload-results: false` to avoid uploading results twice.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Node.js from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
npm ci
npm test
```

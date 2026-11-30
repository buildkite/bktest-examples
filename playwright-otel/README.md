# Playwright OpenTelemetry

Send Playwright results to Test Engine as OpenTelemetry spans, including spans for steps, actions, and assertions. See also the [quick start](../playwright/) and [test collector](../playwright-collector/) setups.

## How it works

This example:

- Selects specs that match `test-file-pattern` with `bktest run`. `bktest` doesn't read this step's results, so it can't retry or mute tests. To enable retries, use the [test collector setup](../playwright-collector/) and set `retry-count`.
- Sends spans through the relay with the reporter in [playwright.config.js](playwright.config.js). Version 3 of the OpenTelemetry SDK requires Node.js 22.15 or later.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":playwright: Playwright (OpenTelemetry)"
  key: playwright-otel
  commands:
    - cd playwright-otel
    - npm ci
    - npx playwright install --with-deps chromium
    - bktest run
  env:
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: playwright-otel
    BUILDKITE_TESTS_OTLP_RELAY: "true"
    BUILDKITE_TESTS_OTLP_RELAY_BATCHING: "true"
  plugins:
    - tests#v1.3.0:
        test-runner: custom
        test-cmd: "npm test -- {{testExamples}}"
        test-file-pattern: "tests/**/*.spec.js"
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: playwright-otel
```

### What to change

- **Directory:** change `cd playwright-otel` and the mise plugin's `dir` to the directory with your `package.json`.
- **Without mise:** remove the mise plugin and install Node.js on the agent.
- **Test files:** set `test-file-pattern` to match only your Playwright tests.
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the test working directory relative to the repository root, or omit it at the root.
- **Browser dependencies:** on Linux, `--with-deps` needs root to install OS packages. Omit it if the agent already has them.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Node.js from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
npm ci
npx playwright install --with-deps chromium
npm test
```

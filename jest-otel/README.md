# Jest OpenTelemetry

Send Jest results to Test Engine as OpenTelemetry spans, including a child span for a `fetch` request. See also the [quick start](../jest/) and [JSON collector](../jest-collector/) setups.

## How it works

- `bktest run` runs Jest in one job and reads the JSON results for muting. This step doesn't retry failed tests.
- On Node.js 22.15 or later, install the packages in [package.json](package.json) and keep the runtime and reporter in [jest.config.js](jest.config.js). The runtime records spans in Jest workers, and the reporter sends them through the relay.

See the [example notes](../docs/example-notes.md) for OpenTelemetry, upload methods, and OIDC token lifetime.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":jest: Jest (OpenTelemetry)"
  key: jest-otel
  commands:
    - cd jest-otel
    - npm ci
    - bktest run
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

- **Directory:** change `cd jest-otel` and the mise plugin's `dir` to the directory with your `package.json`.
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the directory you run Jest from, relative to the repository root, or remove it if you run from the root.
- **Results:** set `result-path` if you want bktest to write Jest's JSON report to a different path.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Node.js from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
npm ci
npm test
```

# Jest

Run Jest and send results to Test Engine, without a test collector. See also the [test collector](../jest-collector/) and [OpenTelemetry](../jest-otel/) setups.

## How it works

This example:

- Splits test files across two jobs with `bktest run`.
- Reads the JSON report and uploads its results with `bktest`. The Tests Buildkite plugin enables uploads.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":jest: Jest"
  key: jest
  parallelism: 2
  commands:
    - cd jest
    - npm ci
    - bktest run
  plugins:
    - tests#v1.3.0:
        test-runner: jest
        result-path: jest-result.json
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: jest
```

### What to change

- **Directory:** change `cd jest` and the mise plugin's `dir` to the directory with your `package.json`.
- **Without mise:** remove the mise plugin and install Node.js on the agent.
- **Test files:** set `test-file-pattern` to match only your Jest tests.
- **Results:** change `result-path` to write the Jest report to a different path.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Node.js from [mise.toml](mise.toml) and run these commands in this directory. This doesn't upload results.

```bash
npm ci
npm test
```

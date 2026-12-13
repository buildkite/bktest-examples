# Jest test collector

Split Jest test files across parallel jobs and send results to Test Engine with the JavaScript test collector. See also the [quick start](../jest/) and [OpenTelemetry](../jest-otel/) setups.

## How it works

This example:

- Splits test files across two jobs with `bktest run`.
- Uploads results through the test collector. Add [`buildkite-test-collector`](package.json) and keep its reporter and `testLocationInResults` in [jest.config.js](jest.config.js).
- Retries failures up to three times. Keep `--runTestsByPath {{testExamples}}` in `retry-cmd` so retries run only the files with failed tests. The 3.7.0 default retry command leaves out these paths.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":jest: Jest (test collector)"
  key: jest-collector
  parallelism: 2
  commands:
    - cd jest-collector
    - npm ci
    - bktest run
  env:
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: jest-collector
  plugins:
    - tests#v1.3.0:
        test-runner: jest
        result-path: jest-result.json
        retry-count: 3
        retry-cmd: "npx jest --runTestsByPath {{testExamples}} --testNamePattern '{{testNamePattern}}' --json --testLocationInResults --outputFile {{resultPath}}"
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: jest-collector
```

### Test Scheduler pool

For Test Scheduler, copy `Plan Jest pool` and [pool-workers.yml](./pool-workers.yml), then [adapt the pair](../docs/test-scheduler-pools.md). `bktest pool run` starts a fresh Jest process for each batch. To have `bktest` upload the results instead, remove `upload-results: false` from the template and the collector reporter from [jest.config.js](jest.config.js). Change both: with only the first change, Test Engine records every result twice, and with only the second, nothing uploads.

```yaml
- label: ":jest: Plan Jest pool"
  key: jest-pool-plan
  commands:
    - cd jest-collector
    - unset BUILDKITE_TEST_ENGINE_API_ACCESS_TOKEN
    - bktest pool plan --pool-lease-max-attempts 2 --pipeline-upload pool-workers.yml
  env:
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: jest-collector
  plugins:
    - tests#v1.3.0:
        test-runner: jest
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
```

### What to change

- **Directory:** change `cd jest-collector` and the mise plugin's `dir` to the directory with your `package.json`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin. Keep `--pipeline-upload` relative to that directory.
- **Without mise:** remove the mise plugin and install Node.js on the agent.
- **Test files:** set `test-file-pattern` to match only your Jest tests. By default, `bktest` can also pick up `*.spec.*` and `*.test.*` files from other runners, such as Playwright or Vitest tests. A job given only files your Jest config excludes fails with `No tests found`.
- **Pool worker template:** change the same directory and location prefix in [pool-workers.yml](pool-workers.yml).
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

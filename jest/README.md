# Jest

Split Jest test files across parallel jobs and send results to Test Engine without a test collector. If you already use a test collector, use the [test collector setup](../jest-collector/) instead. See also the [OpenTelemetry setup](../jest-otel/).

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

### Test Scheduler pool

For Test Scheduler, copy `Plan Jest pool` and [pool-workers.yml](./pool-workers.yml), then [adapt the pair](../docs/test-scheduler-pools.md). `bktest pool run` starts a fresh Jest process for each batch, and `bktest` uploads each batch's results. The Tests Buildkite plugin enables uploads.

```yaml
- label: ":jest: Plan Jest pool"
  key: jest-pool-plan
  commands:
    - cd jest
    - unset BUILDKITE_TEST_ENGINE_API_ACCESS_TOKEN
    - bktest pool plan --pool-lease-max-attempts 2 --pipeline-upload pool-workers.yml
  plugins:
    - tests#v1.3.0:
        test-runner: jest
        client-version: "${BKTEST_VERSION:-3.7.0}"
```

### What to change

- **Directory:** change `cd jest` and the mise plugin's `dir` to the directory with your `package.json`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin. Keep `--pipeline-upload` relative to that directory.
- **Pool worker template:** change the same directory in [pool-workers.yml](pool-workers.yml).
- **Without mise:** remove the mise plugin and install Node.js on the agent.
- **Test files:** set `test-file-pattern` to match only your Jest tests. By default, `bktest` can also pick up `*.spec.*` and `*.test.*` files from other runners, such as Playwright or Vitest tests. A job given only files your Jest config excludes fails with `No tests found`.
- **Results:** change `result-path` to write the Jest report to a different path. Jest doesn't create the directory, so use one that exists or run `mkdir -p` first.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Node.js from [mise.toml](mise.toml) and run these commands in this directory. This doesn't upload results.

```bash
npm ci
npm test
```

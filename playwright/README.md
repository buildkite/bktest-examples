# Playwright

Split Playwright specs across parallel jobs and send results to Test Engine without a test collector. If you already use a test collector, use the [test collector setup](../playwright-collector/) instead. See also the [OpenTelemetry setup](../playwright-otel/).

## How it works

This example:

- Splits spec files across two jobs with `bktest run`.
- Reads the JSON report and uploads its results with `bktest`. The Tests Buildkite plugin enables uploads. The JSON reporter is set in [playwright.config.js](playwright.config.js).

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":playwright: Playwright"
  key: playwright
  parallelism: 2
  commands:
    - cd playwright
    - npm ci
    - npx playwright install --with-deps chromium
    - bktest run
  plugins:
    - tests#v1.3.0:
        test-runner: playwright
        result-path: tmp/playwright-results.json
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: playwright
```

### Test Scheduler pool

For Test Scheduler, copy `Plan Playwright pool` and [pool-workers.yml](./pool-workers.yml), then [adapt the pair](../docs/test-scheduler-pools.md). `bktest pool run` starts a fresh Playwright process for each batch, and `bktest` uploads each batch's results. The Tests Buildkite plugin enables uploads.

```yaml
- label: ":playwright: Plan Playwright pool"
  key: playwright-pool-plan
  commands:
    - cd playwright
    - unset BUILDKITE_TEST_ENGINE_API_ACCESS_TOKEN
    - bktest pool plan --pool-lease-max-attempts 2 --pipeline-upload pool-workers.yml
  plugins:
    - tests#v1.3.0:
        test-runner: playwright
        client-version: "${BKTEST_VERSION:-3.7.0}"
```

### What to change

- **Directory:** change `cd playwright` and the mise plugin's `dir` to the directory with your `package.json`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin. Keep `--pipeline-upload` relative to that directory.
- **Pool worker template:** change the same directory in [pool-workers.yml](pool-workers.yml).
- **Without mise:** remove the mise plugin and install Node.js on the agent.
- **Test files:** set `test-file-pattern` to match only your Playwright tests. By default, `bktest` can also pick up `*.spec.*` and `*.test.*` files from other runners, such as Jest or Vitest tests. A job given only files outside your Playwright config can fail with `No tests found`.
- **Results:** match `result-path` to the JSON reporter's output file.
- **Browser dependencies:** `--with-deps` installs OS packages and requires root. Omit it on agents that already have those packages.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Node.js from [mise.toml](mise.toml) and run these commands in this directory. This doesn't upload results.

```bash
npm ci
npx playwright install chromium
npm test
```

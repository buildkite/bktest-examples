# Playwright test collector

Split Playwright specs across parallel jobs and send results to Test Engine with the JavaScript test collector. See also the [quick start](../playwright/) and [OpenTelemetry](../playwright-otel/) setups.

## How it works

This example:

- Splits spec files across two jobs with `bktest run`.
- Uploads results through the test collector. Install the packages in [package.json](package.json). Keep the collector and JSON reporters in [playwright.config.js](playwright.config.js) so `bktest` can also read the results.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":playwright: Playwright (test collector)"
  key: playwright-collector
  parallelism: 2
  commands:
    - cd playwright-collector
    - npm ci
    - npx playwright install --with-deps chromium
    - bktest run
  env:
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: playwright-collector
  plugins:
    - tests#v1.3.0:
        test-runner: playwright
        test-file-pattern: "tests/**/*.spec.js"
        result-path: tmp/playwright-results.json
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: playwright-collector
```

### Test Scheduler pool

For Test Scheduler, copy `Plan Playwright pool` and [pool-workers.yml](./pool-workers.yml), then [adapt the pair](../docs/test-scheduler-pools.md). `bktest pool run` starts a fresh Playwright process for each batch. To have `bktest` upload the results instead, remove `upload-results: false` from the template and the collector reporter from [playwright.config.js](playwright.config.js). Change both: with only the first change, Test Engine records every result twice, and with only the second, nothing uploads.

```yaml
- label: ":playwright: Plan Playwright pool"
  key: playwright-pool-plan
  commands:
    - cd playwright-collector
    - unset BUILDKITE_TEST_ENGINE_API_ACCESS_TOKEN
    - bktest pool plan --pool-lease-max-attempts 2 --pipeline-upload pool-workers.yml
  env:
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: playwright-collector
  plugins:
    - tests#v1.3.0:
        test-runner: playwright
        test-file-pattern: "tests/**/*.spec.js"
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
```

### What to change

- **Directory:** change `cd playwright-collector` and the mise plugin's `dir` to the directory with your `package.json`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin. Keep `--pipeline-upload` relative to that directory.
- **Without mise:** remove the mise plugin and install Node.js on the agent.
- **Test files:** set `test-file-pattern` to match only your Playwright tests. By default, `bktest` can also pick up `*.spec.*` and `*.test.*` files from other runners, such as Jest or Vitest tests. A job given only files outside your Playwright config can fail with `No tests found`.
- **Pool worker template:** change the same directory, test file pattern, and location prefix in [pool-workers.yml](pool-workers.yml).
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the test working directory relative to the repository root, or omit it at the root.
- **Results:** match `result-path` to the JSON reporter's output file.
- **Browser dependencies:** `--with-deps` installs OS packages and requires root. Omit it on agents that already have those packages.
- **Upload method:** keep `upload-results: false` to avoid uploading results twice.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Node.js from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
npm ci
npx playwright install chromium
npm test
```

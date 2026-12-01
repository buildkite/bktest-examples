# Vitest

Split Vitest tests across parallel jobs and send results to Test Engine without a test collector. See also the [test collector](../vitest-collector/) and [OpenTelemetry](../vitest-otel/) setups.

## How it works

This example:

- Splits test files across two jobs with `bktest run`.
- Reads the JSON report and uploads its results with `bktest`. The Tests Buildkite plugin enables uploads.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":vitest: Vitest"
  key: vitest
  parallelism: 2
  commands:
    - cd vitest
    - npm ci
    - bktest run
  plugins:
    - tests#v1.3.0:
        test-runner: vitest
        result-path: tmp/vitest-results.json
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: vitest
```

### What to change

- **Directory:** change `cd vitest` and the mise plugin's `dir` to the directory with your `package.json`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin.
- **Without mise:** remove the mise plugin and install Node.js on the agent.
- **Test files:** set `test-file-pattern` to match only your Vitest tests. By default, `bktest` can also pick up `*.spec.*` and `*.test.*` files from other runners, such as Jest or Playwright tests. Vitest can run those files, or fail if its config excludes all of them.
- **Results:** change `result-path` to write the Vitest JSON report to a different path. `bktest` passes it to Vitest as `--outputFile`.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Node.js from [mise.toml](mise.toml) and run these commands in this directory. This doesn't upload results.

```bash
npm ci
npm test
```

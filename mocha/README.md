# Mocha

Split Mocha test files across parallel jobs and send results to Test Engine with the JavaScript test collector.

## How it works

This example:

- Splits whole files across two jobs with `bktest run` and the custom runner. `bktest` doesn't read Mocha results, so it can't retry or mute tests.
- Uploads results with the collector's reporter. Install the packages in [package.json](package.json). [reporter-config.json](reporter-config.json) enables both the console and collector reporters.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":mocha: Mocha"
  key: mocha
  parallelism: 2
  commands:
    - cd mocha
    - npm ci
    - bktest run
  env:
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: mocha
  plugins:
    - tests#v1.3.0:
        test-runner: custom
        test-cmd: "npx mocha {{testExamples}} --reporter mocha-multi-reporters --reporter-options configFile=reporter-config.json"
        test-file-pattern: "src/**/*.test.js"
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: mocha
```

### What to change

- **Directory:** change `cd mocha` and the mise plugin's `dir` to the directory with your `package.json`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin. Point `test-cmd` to your reporter config.
- **Without mise:** remove the mise plugin and install Node.js on the agent.
- **Test files:** set `test-file-pattern` to match only your Mocha tests.
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the test working directory relative to the repository root, or omit it at the root.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Node.js from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
npm ci
npm test
```

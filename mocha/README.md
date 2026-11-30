# Mocha

Split Mocha test files across parallel jobs and send results to Test Engine with the JavaScript test collector.

## How it works

- `bktest run` splits whole files across two jobs with the custom runner. It doesn't read Mocha results, so it can't retry or mute tests.
- [reporter-config.json](reporter-config.json) enables the console reporter and the collector's reporter. The collector uploads results.

See the [example notes](../docs/example-notes.md) for upload methods and OIDC token lifetime.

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

- **Directory:** change `cd mocha` and the mise plugin's `dir` to the directory with your `package.json`. Set `test-file-pattern` to match your test files and point `test-cmd` to your reporter config.
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the directory you run Mocha from so reported file locations are relative to the repository root. Remove it if you run from the root.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Node.js from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
npm ci
npm test
```

# Cucumber

Run Cucumber and send results to Test Engine, without a test collector. See also the [test collector](../cucumber-collector/) setup.

## How it works

This example:

- Splits features across two jobs with `bktest run`.
- Reads the JSON report and uploads its results with `bktest`. The Tests Buildkite plugin enables uploads.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":cucumber: Cucumber"
  key: cucumber
  parallelism: 2
  commands:
    - cd cucumber
    - bundle install
    - mkdir -p tmp
    - bktest run
  plugins:
    - tests#v1.3.0:
        test-runner: cucumber
        test-cmd: "bundle exec cucumber --format pretty --format json --out {{resultPath}} {{testExamples}}"
        result-path: tmp/cucumber.json
        location-prefix: cucumber
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: cucumber
```

### What to change

- **Directory:** change `cd cucumber` and the mise plugin's `dir` to the directory with your `Gemfile`.
- **Location prefix:** set `location-prefix` to the test working directory relative to the repository root, or omit it at the root.
- **Results:** keep `mkdir -p tmp` aligned with `result-path`. The JSON formatter doesn't create the directory.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Ruby from [mise.toml](mise.toml) and run these commands in this directory. This doesn't upload results.

```bash
bundle install
bundle exec cucumber
```

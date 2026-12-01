# Cucumber

Split Cucumber features across parallel jobs and send results to Test Engine without a test collector. If you already use a test collector, use the [test collector setup](../cucumber-collector/) instead.

## How it works

This example:

- Splits features across two jobs with `bktest run`.
- Reads the JSON report and uploads its results with `bktest`. The Tests Buildkite plugin enables uploads.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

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
    - bundle exec bktest run
  plugins:
    - tests#v1.3.0:
        test-runner: cucumber
        result-path: tmp/cucumber.json
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: cucumber
```

### What to change

- **Directory:** change `cd cucumber` and the mise plugin's `dir` to the directory with your `Gemfile`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin.
- **Without mise:** remove the mise plugin and install Ruby on the agent.
- **Bundler:** keep `bundle exec` so `bktest` discovers and runs scenarios with your bundle. Remove it if the right `cucumber` is already on `PATH`.
- **Results:** keep `mkdir -p tmp` aligned with `result-path`. The JSON formatter doesn't create the directory.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Ruby from [mise.toml](mise.toml) and run these commands in this directory. This doesn't upload results.

```bash
bundle install
bundle exec cucumber
```

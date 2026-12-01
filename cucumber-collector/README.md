# Cucumber test collector

Split Cucumber features across parallel jobs and send results to Test Engine with the Ruby test collector. See also the [quick start](../cucumber/) setup.

## How it works

This example:

- Splits features across two jobs with `bktest run`.
- Uploads results through the test collector. Add [`buildkite-test_collector`](Gemfile) and enable the Cucumber hook in [env.rb](features/support/env.rb).

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":cucumber: Cucumber (test collector)"
  key: cucumber-collector
  parallelism: 2
  commands:
    - cd cucumber-collector
    - bundle install
    - mkdir -p tmp
    - bundle exec bktest run
  env:
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: cucumber-collector
  plugins:
    - tests#v1.3.0:
        test-runner: cucumber
        result-path: tmp/cucumber.json
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: cucumber-collector
```

### What to change

- **Directory:** change `cd cucumber-collector` and the mise plugin's `dir` to the directory with your `Gemfile`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin.
- **Without mise:** remove the mise plugin and install Ruby on the agent.
- **Bundler:** keep `bundle exec` so `bktest` discovers and runs scenarios with your bundle. Remove it if the right `cucumber` is already on `PATH`.
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the test working directory relative to the repository root, or omit it at the root.
- **Results:** keep `mkdir -p tmp` aligned with `result-path`. The JSON formatter doesn't create the directory.
- **Upload method:** keep `upload-results: false` to avoid uploading results twice.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Ruby from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
bundle install
bundle exec cucumber
```

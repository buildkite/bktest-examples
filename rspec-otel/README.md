# RSpec OpenTelemetry

Send RSpec results and Active Record spans to Test Engine with the Ruby test collector. See also the [quick start](../rspec/README.md) and [test collector](../rspec-collector/README.md) setups.

## How it works

This example:

- Runs RSpec in one job with `bktest run`.
- Sends results and spans through the [OpenTelemetry relay](../docs/example-notes.md#opentelemetry). On Ruby 3.3 or later, install the gems from [Gemfile](Gemfile) and enable OpenTelemetry in [spec_helper.rb](spec/spec_helper.rb). See the [flying field spec](spec/flying_field_spec.rb) for sample database spans.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":rspec: RSpec (OpenTelemetry)"
  key: rspec-otel
  commands:
    - cd rspec-otel
    - bundle install
    - bktest run
  env:
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: rspec-otel
    BUILDKITE_TESTS_OTLP_RELAY: "true"
  plugins:
    - tests#v1.3.0:
        test-runner: rspec
        result-path: tmp/rspec.json
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: rspec-otel
```

### What to change

- **Directory:** change `cd rspec-otel` and the mise plugin's `dir` to the directory with your `Gemfile`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin.
- **Without mise:** remove the mise plugin and install Ruby on the agent.
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the test working directory relative to the repository root, or omit it at the root.
- **Results:** change `result-path` to write the RSpec JSON report to a different path.
- **Upload method:** keep `upload-results: false` to avoid uploading results twice.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Ruby from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
bundle install
bundle exec rspec
```

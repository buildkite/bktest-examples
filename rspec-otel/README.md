# RSpec OpenTelemetry

Send RSpec results and Active Record spans to Test Engine with the Ruby test collector. See also the [quick start](../rspec/README.md) and [JSON collector](../rspec-collector/README.md) setups.

## How it works

- `bktest run` runs RSpec in one job. On Ruby 3.3 or later, install the gems from [Gemfile](Gemfile) and enable OpenTelemetry in [spec_helper.rb](spec/spec_helper.rb).
- The collector sends results through the relay. The [widget spec](spec/widget_spec.rb) adds `Widget.create!`, `Widget#save!`, and `Widget query` spans.

See the [example notes](../docs/example-notes.md) for OpenTelemetry, upload methods, and OIDC token lifetime.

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

- **Directory:** change `cd rspec-otel` and the mise plugin's `dir` to the directory with your `Gemfile`.
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the directory you run RSpec from, relative to the repository root, or remove it if you run from the root.
- **Results:** set `result-path` if you want bktest to write RSpec's JSON report to a different path.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Ruby from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
bundle install
bundle exec rspec
```

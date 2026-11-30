# RSpec

Split RSpec specs across parallel jobs and send the results to Test Engine, without a test collector. See also the [Ruby test collector](../rspec-collector/README.md) and [OpenTelemetry](../rspec-otel/README.md) setups.

## How it works

This example:

- Splits spec files across two jobs with `bktest run`.
- Reads RSpec's JSON report and uploads the results with `bktest`. The Tests Buildkite plugin enables uploads.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":rspec: RSpec"
  key: rspec
  parallelism: 2
  commands:
    - cd rspec
    - bundle install
    - bktest run
  plugins:
    - tests#v1.3.0:
        test-runner: rspec
        result-path: tmp/rspec.json
        location-prefix: rspec
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: rspec
```

### What to change

- **Directory:** change `cd rspec` and the mise plugin's `dir` to the directory with your `Gemfile`.
- **Location prefix:** set `location-prefix` to the test working directory relative to the repository root, or omit it at the root.
- **Results:** change `result-path` to write the RSpec JSON report to a different path.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Ruby from [mise.toml](mise.toml) and run these commands in this directory. This doesn't upload results.

```bash
bundle install
bundle exec rspec
```

# RSpec

Split RSpec specs across parallel jobs and send results to Test Engine without a test collector. If you already use a test collector, use the [test collector setup](../rspec-collector/README.md) instead. See also the [OpenTelemetry setup](../rspec-otel/README.md).

## How it works

This example:

- Splits spec files across two jobs with `bktest run`.
- Reads RSpec's JSON report and uploads the results with `bktest`. The Tests Buildkite plugin enables uploads.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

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
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: rspec
```

### What to change

- **Directory:** change `cd rspec` and the mise plugin's `dir` to the directory with your `Gemfile`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin.
- **Without mise:** remove the mise plugin and install Ruby on the agent.
- **Results:** change `result-path` to write the RSpec JSON report to a different path.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Ruby from [mise.toml](mise.toml) and run these commands in this directory. This doesn't upload results.

```bash
bundle install
bundle exec rspec
```

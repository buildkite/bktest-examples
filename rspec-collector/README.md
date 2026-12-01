# RSpec test collector

Split RSpec specs across parallel jobs and send JSON results to Test Engine with the Ruby test collector. See also the [quick start](../rspec/README.md) and [OpenTelemetry](../rspec-otel/README.md) setups.

## How it works

This example:

- Splits spec files across two jobs with `bktest run`.
- Uploads results through the Ruby test collector. Add [`buildkite-test_collector`](Gemfile) and enable the RSpec hook in [spec_helper.rb](spec/spec_helper.rb).

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":rspec: RSpec (test collector)"
  key: rspec-collector
  parallelism: 2
  commands:
    - cd rspec-collector
    - bundle install
    - bktest run
  env:
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: rspec-collector
  plugins:
    - tests#v1.3.0:
        test-runner: rspec
        result-path: tmp/rspec.json
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: rspec-collector
```

### Test Scheduler pool

For Test Scheduler, copy `Plan RSpec pool` and [pool-workers.yml](./pool-workers.yml), then [adapt the pair](../docs/test-scheduler-pools.md). `bktest pool run -- bundle exec buildkite-rspec` keeps one RSpec process in each worker. It doesn't use the relay, so the collector uploads with the plugin's token.

```yaml
- label: ":rspec: Plan RSpec pool"
  key: rspec-pool-plan
  commands:
    - cd rspec-collector
    # Planning can load the specs to discover individual examples.
    - bundle install
    # Scheduler requests need job identity claims that the plugin's token lacks.
    - unset BUILDKITE_TEST_ENGINE_API_ACCESS_TOKEN
    - bktest pool plan --pool-lease-max-attempts 2 --pipeline-upload pool-workers.yml
  plugins:
    - tests#v1.3.0:
        test-runner: rspec
        result-path: tmp/rspec.json
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: rspec-collector
```

### What to change

- **Directory:** change `cd rspec-collector` and the mise plugin's `dir` to the directory with your `Gemfile`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin. Keep `--pipeline-upload` relative to that directory.
- **Without mise:** remove the mise plugin and install Ruby on the agent.
- **Pool worker template:** change the same directory in [pool-workers.yml](pool-workers.yml).
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the test working directory relative to the repository root, or omit it at the root.
- **Upload method:** keep `upload-results: false` to avoid uploading results twice.
- **Results:** change `result-path` to write the RSpec JSON report to a different path.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Ruby from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
bundle install
bundle exec rspec
```

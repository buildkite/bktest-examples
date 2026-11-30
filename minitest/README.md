# Minitest

Split Minitest files across parallel jobs and send the results to Test Engine with the Ruby test collector.

## How it works

This example:

- Finds test files with `test-file-pattern` and passes each job's files to [Rake](Rakefile) in `TEST_FILES`.
- Uploads results through the Ruby test collector. Add the gem from [Gemfile](Gemfile) and require [the test helper](test/test_helper.rb) from each test file. The helper starts Minitest with `minitest/autorun` and configures the collector.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":ruby: Minitest"
  key: minitest
  parallelism: 2
  commands:
    - cd minitest
    - bundle install
    - bktest run
  env:
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: minitest
  plugins:
    - tests#v1.3.0:
        test-runner: custom
        test-cmd: "bundle exec rake test TEST_FILES='{{testExamples}}'"
        test-file-pattern: "test/**/*_test.rb"
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: minitest
```

### What to change

- **Directory:** change `cd minitest` and the mise plugin's `dir` to the directory with your `Gemfile`.
- **Without mise:** remove the mise plugin and install Ruby on the agent.
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the test working directory relative to the repository root, or omit it at the root.
- **Test files:** set `test-file-pattern` to match only your Minitest tests. Keep the `TEST_FILES` handling in your Rake task so each job runs only its assigned files.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Ruby from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
bundle install
bundle exec rake test
```

## Limits

Keep `minitest` on `~> 5.0`. Minitest 6 no longer loads plugins automatically, and this collector version doesn't opt in. The custom runner doesn't read results, so `bktest` can't retry or mute these tests.

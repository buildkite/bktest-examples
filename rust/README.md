# Rust with nextest

Split nextest test binaries across parallel jobs and send JUnit results to Test Engine without a test collector.

## How it works

This example:

- Lists test binaries in each job with [bin/discover](bin/discover). `bktest run` splits them across two jobs and passes each job's assignments to [bin/test](bin/test).
- Writes JUnit results with [the nextest config](.config/nextest.toml). `bin/test` tags results with binary IDs for timing-based splits, and `bktest` uploads them.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":rust: Rust / nextest"
  key: rust-nextest
  parallelism: 2
  commands:
    - cd rust
    - mkdir -p target
    - bin/discover > target/selectors.txt
    - bktest run
  env:
    BUILDKITE_TEST_ENGINE_SELECTOR_FILE: target/selectors.txt
  plugins:
    - tests#v1.3.0:
        test-runner: custom
        test-cmd: "bin/test {{testExamples}}"
        result-path: target/nextest/ci/buildkite.xml
        client-version: "${BKTEST_VERSION:-3.7.0}"
        tags:
          - "language.name=rust"
          - "test.framework.name=nextest"
    - mise#v1.1.6:
        dir: rust
  artifact_paths:
    - rust/target/nextest/ci/buildkite.xml
```

### What to change

- **Directory:** change `cd rust` and the mise plugin's `dir` to your Cargo workspace. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin. Copy both scripts and merge the nextest config into yours.
- **Without mise:** remove the mise plugin and install Rust and nextest on the agent. Both scripts also need Python 3.8 or later.
- **Paths:** update `artifact_paths` to the report's path from the checkout root. If you move the report, keep `result-path` in sync with `bin/test`. If you move the selector file, update the redirect and `BUILDKITE_TEST_ENGINE_SELECTOR_FILE` together.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Python 3.8 or later, Rust from [rust-toolchain.toml](rust-toolchain.toml), and nextest from [mise.toml](mise.toml). Run these commands in this directory. This doesn't upload results.

```bash
bin/discover
bin/test rust-example::arithmetic
```

## Limits

- A binary stays on one job. Run doctests separately.
- `bktest` can't retry individual tests. Muting doesn't change the job outcome: nextest exits with `100` for test failures, and `bktest` only treats exit code `1` as muted failures.

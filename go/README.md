# Go

Split Go tests across parallel jobs and upload the results to Test Engine without a test collector.

## How it works

This example:

- Installs Go and `gotestsum` from [mise.toml](mise.toml).
- Splits Go packages across two jobs with `bktest run`.
- Uploads test results through the Tests Buildkite plugin's built-in upload.

## Pipeline step

Copy this step into your pipeline's `steps` list:

```yaml
- label: ":golang: Go test"
  key: go-test
  parallelism: 2
  commands:
    - cd go
    - bktest run
  plugins:
    - tests#v1.3.0:
        test-runner: gotest
        result-path: tmp/gotest-result.jsonl
        client-version: "${BKTEST_VERSION:-3.7.0}"
        tags:
          - "language.name=go"
          - "test.framework.name=go-test"
    - mise#v1.1.6:
        dir: go
```

### What to change

- On the first run, the Tests Buildkite plugin creates a test suite named after your pipeline if no suite with that slug exists. To upload to an existing suite, add your pipeline to that suite's [OIDC policy](https://buildkite.com/docs/pipelines/configure/tests/test-collection/oidc). Set `suite-slug` if the suite's slug differs from your pipeline's. See [OIDC token lifetime](../docs/example-notes.md#oidc-token-lifetime) for jobs that need a different token lifetime.
- Put [mise.toml](mise.toml) where you run Go tests. If that's your repository root, remove `cd go` and set the mise plugin's `dir` to `.`. For another subdirectory, change both paths to match. If you don't use mise, install [`gotestsum`](https://github.com/gotestyourself/gotestsum) before `bktest run`.
- `client-version` pins the Test Engine Client version. This repository sets `BKTEST_VERSION` to test other releases. In your pipeline, you can use a plain version, such as `client-version: "3.7.0"`.

## Run locally

With [mise installed](https://mise.jdx.dev/installing-mise.html), run these commands from this directory. They don't upload results.

```bash
mise trust
mise exec -- go test ./...
```

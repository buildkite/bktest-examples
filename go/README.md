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

- Add an [OIDC policy](https://buildkite.com/docs/pipelines/configure/tests/test-collection/oidc) for your pipeline. The test suite defaults to your pipeline slug. Set `suite-slug` only if your suite uses a different slug. See [OIDC token lifetime](../docs/example-notes.md#oidc-token-lifetime) for jobs that need a different token lifetime.
- Put [mise.toml](mise.toml) where you run Go tests. If that's your repository root, remove `cd go` and set the mise plugin's `dir` to `.`. For another subdirectory, change both paths to match.

## Run locally

With [mise installed](https://mise.jdx.dev/installing-mise.html), run these commands from this directory. They don't upload results.

```bash
mise trust
mise exec -- go test ./...
```

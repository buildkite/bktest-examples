# Go

Split `go test` across parallel jobs and send the results to Test Engine, without a test collector.

## How it works

This example:

- Installs Go and gotestsum with [mise](mise.toml).
- Splits the packages across two jobs with `bktest run`, which runs them with gotestsum.
- Uploads the results with bktest. The Tests Buildkite plugin enables uploads.

## Pipeline step

Copy this step into your pipeline:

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

- **Directory:** change `cd go` and the mise plugin's `dir` to the directory with your `go.mod`.
- **Without mise:** remove the mise plugin, and install Go and gotestsum on your agents.
- **Test suite:** results go to a suite named after your pipeline, which the plugin creates if it doesn't exist. To use another suite, set `suite-slug` and add your pipeline to the suite's [OIDC policy](https://buildkite.com/docs/pipelines/configure/tests/test-collection/oidc).
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Run the tests from this directory with [mise](https://mise.jdx.dev/installing-mise.html). This doesn't upload results.

```bash
mise trust
mise exec -- go test ./...
```

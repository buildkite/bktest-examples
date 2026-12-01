# Go

Split `go test` across parallel jobs and send the results to Test Engine, without a test collector.

## How it works

This example:

- Installs Go and gotestsum with [mise](mise.toml).
- Splits the packages across two jobs with `bktest run`, which runs them with gotestsum.
- Uploads the results with `bktest`. The Tests Buildkite plugin enables uploads.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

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

- **Directory:** change `cd go` and the mise plugin's `dir` to the directory with your `go.mod`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin.
- **Without mise:** remove the mise plugin and install Go and gotestsum on the agent.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Go from [mise.toml](mise.toml) and run this command in this directory. This doesn't upload results.

```bash
go test ./...
```

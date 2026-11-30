# pytest

Split pytest test files across parallel jobs and send results to Test Engine without a test collector. See also the [test collector](../pytest-collector/) and [OpenTelemetry](../pytest-otel/) setups.

## How it works

This example:

- Splits test files across two jobs with `bktest run`.
- Reads the JUnit XML report and uploads its results with `bktest`. The Tests Buildkite plugin enables uploads.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":pytest: pytest"
  key: pytest
  parallelism: 2
  commands:
    - cd pytest
    - pip install -r requirements.txt
    - bktest run
  plugins:
    - tests#v1.3.0:
        test-runner: pytest
        test-file-pattern: "tests/**/test_*.py"
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: pytest
```

### What to change

- **Directory:** change `cd pytest` and the mise plugin's `dir` to the directory with your `requirements.txt`, or remove both at the repository root.
- **Without mise:** remove the mise plugin and install Python on the agent.
- **Test files:** set `test-file-pattern` to match only your pytest tests. This keeps `bktest` from collecting tests in virtual environments.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Python from [mise.toml](mise.toml) and run these commands in this directory. This doesn't upload results.

```bash
pip install -r requirements.txt
pytest
```

## Limits

Don't install `buildkite-test-collector` with this setup. If `bktest` can import it, `bktest` reads the collector's JSON results. Both can then upload the same results. For collector uploads, use the [pytest test collector example](../pytest-collector/) instead.

Tag filters require the Python test collector.

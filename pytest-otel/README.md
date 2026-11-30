# pytest OpenTelemetry

Send pytest results and SQLite spans to Test Engine with the Python test collector. See also the [quick start](../pytest/) and [JSON collector](../pytest-collector/) setups.

## How it works

- `bktest run` starts pytest in one job with three workers to show OpenTelemetry collection under xdist.
- Install the packages in [requirements.txt](requirements.txt) and instrument SQLite in [conftest.py](conftest.py). The collector creates the OpenTelemetry provider and sends spans through the relay.

See the [example notes](../docs/example-notes.md) for OpenTelemetry, upload methods, and OIDC token lifetime.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":pytest: pytest (OpenTelemetry)"
  key: pytest-otel
  commands:
    - cd pytest-otel
    - pip install -r requirements.txt
    - bktest run
  env:
    BUILDKITE_ANALYTICS_OTEL_ENABLED: "true"
    BUILDKITE_TESTS_OTLP_RELAY: "true"
    PYTEST_ADDOPTS: "-n 3"
  plugins:
    - tests#v1.3.0:
        test-runner: pytest
        test-file-pattern: "tests/**/test_*.py"
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: pytest-otel
```

### What to change

- **Directory:** change `cd pytest-otel` and the mise plugin's `dir` to your pytest project directory. Set `test-file-pattern` to match your tests.
- **Location prefix:** don't set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` for pytest. The Python test collector ignores it, so selectors won't match.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Python from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
pip install -r requirements.txt
BUILDKITE_ANALYTICS_OTEL_ENABLED=true pytest -n 3
```

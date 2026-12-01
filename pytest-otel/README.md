# pytest OpenTelemetry

Send pytest results and SQLite spans to Test Engine with the Python test collector. See also the [quick start](../pytest/) and [test collector](../pytest-collector/) setups.

## How it works

This example:

- Runs pytest in one job with three xdist workers.
- Sends SQLite spans through the [OpenTelemetry relay](../docs/example-notes.md#opentelemetry) with the Python test collector. Install the packages in [requirements.txt](requirements.txt) and instrument SQLite in [conftest.py](conftest.py).

See the [example notes](../docs/example-notes.md) for shared settings and limits.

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

- **Directory:** change `cd pytest-otel` and the mise plugin's `dir` to the directory with your `requirements.txt`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin.
- **Without mise:** remove the mise plugin and install Python on the agent.
- **Test files:** set `test-file-pattern` to match only your pytest tests.
- **Workers:** install `pytest-xdist` to use `-n 3`, or remove the flag.
- **Location prefix:** don't set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` for pytest. The Python test collector ignores it, so selectors won't match.
- **Upload method:** keep `upload-results: false` to avoid uploading results twice.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Python from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
pip install -r requirements.txt
BUILDKITE_ANALYTICS_OTEL_ENABLED=true pytest -n 3
```

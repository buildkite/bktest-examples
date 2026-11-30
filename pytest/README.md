# pytest

Run pytest and send results to Test Engine, without a test collector. See also the [test collector](../pytest-collector/) and [OpenTelemetry](../pytest-otel/) setups.

## How it works

This example:

- Splits test files across two jobs with `bktest run`.
- Reads the JUnit XML report and uploads its results with `bktest`. The Tests Buildkite plugin enables uploads.

See the [example notes](../docs/example-notes.md) for the test suite, upload methods, and OIDC token lifetime.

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
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: pytest
```

### What to change

- **Directory:** change `cd pytest` and the mise plugin's `dir` to the directory with your `requirements.txt`.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Python from [mise.toml](mise.toml) and run these commands in this directory. This doesn't upload results.

```bash
pip install -r requirements.txt
pytest
```

## Limits

Don't install `buildkite-test-collector` with this setup. When `bktest` can import it, the client switches to JSON results, and the collector can upload the same results again. For collector uploads, use the [pytest test collector example](../pytest-collector/) instead.

Tag filters require the Python test collector.

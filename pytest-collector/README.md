# pytest test collector

Split pytest test files across parallel jobs and send results to Test Engine with the Python test collector. See also the [quick start](../pytest/), [OpenTelemetry](../pytest-otel/), and [tag filters](../pytest-tag-filters/) setups.

## How it works

This example:

- Splits test files across two jobs with `bktest run`.
- Uploads results through the test collector. Add [`buildkite-test-collector`](requirements.txt). pytest loads it automatically. In [pytest.ini](pytest.ini), `pythonpath = .` lets pytest import `repair_invoice.py` from this directory.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":pytest: pytest (test collector)"
  key: pytest-collector
  parallelism: 2
  commands:
    - cd pytest-collector
    - pip install -r requirements.txt
    - bktest run
  plugins:
    - tests#v1.3.0:
        test-runner: pytest
        test-file-pattern: "tests/**/test_*.py"
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: pytest-collector
```

### xdist

`pytest (with xdist)` runs three workers in each job through `PYTEST_ADDOPTS`.

```yaml
- label: ":pytest: pytest (with xdist)"
  key: pytest-collector-xdist
  parallelism: 2
  commands:
    - cd pytest-collector
    - pip install -r requirements.txt
    - bktest run
  env:
    PYTEST_ADDOPTS: "-n 3"
  plugins:
    - tests#v1.3.0:
        test-runner: pytest
        test-file-pattern: "tests/**/test_*.py"
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: pytest-collector
```

### Test Scheduler pools

- `Plan pytest pool` uploads [pool-workers.yml](./pool-workers.yml). `bktest pool run` starts a fresh pytest process for each batch. To have `bktest` upload the results instead, remove `upload-results: false` from the template and `buildkite-test-collector` from [requirements.txt](requirements.txt). Change both: with only the first change, Test Engine records every result twice, and with only the second, nothing uploads.
- `Plan persistent pytest pool` uploads [pool-workers-persistent.yml](./pool-workers-persistent.yml). `bktest pool run -- buildkite-pytest` keeps one process per worker, so startup and session fixtures run once. `buildkite-pytest` needs collector 1.10.0 or later; this example pins 1.10.0.

For either pool example, copy the planner and its template, then [adapt the pair](../docs/test-scheduler-pools.md).

```yaml
- label: ":pytest: Plan pytest pool"
  key: pytest-pool-plan
  commands:
    - cd pytest-collector
    # Planning can collect individual tests from files flagged by Test Engine.
    - pip install -r requirements.txt
    - unset BUILDKITE_TEST_ENGINE_API_ACCESS_TOKEN
    - bktest pool plan --pool-lease-max-attempts 2 --pipeline-upload pool-workers.yml
  plugins:
    - tests#v1.3.0:
        test-runner: pytest
        test-file-pattern: "tests/**/test_*.py"
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: pytest-collector
```

```yaml
- label: ":pytest: Plan persistent pytest pool"
  key: pytest-persistent-pool-plan
  commands:
    - cd pytest-collector
    - pip install -r requirements.txt
    - unset BUILDKITE_TEST_ENGINE_API_ACCESS_TOKEN
    - bktest pool plan --pool-lease-max-attempts 2 --pipeline-upload pool-workers-persistent.yml
  plugins:
    - tests#v1.3.0:
        test-runner: pytest
        test-file-pattern: "tests/**/test_*.py"
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: pytest-collector
```

### What to change

- **Directory:** change `cd pytest-collector` and the mise plugin's `dir` to the directory with your `requirements.txt`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin. Keep `--pipeline-upload` relative to that directory.
- **Without mise:** remove the mise plugin and install Python on the agent.
- **Test files:** set `test-file-pattern` to match only your pytest tests.
- **Pool worker templates:** change the same directory and test file pattern in [pool-workers.yml](pool-workers.yml) and [pool-workers-persistent.yml](pool-workers-persistent.yml).
- **Location prefix:** don't set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` for pytest. The Python test collector ignores it, so selectors won't match.
- **Upload method:** keep `upload-results: false` to avoid uploading results twice.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Python from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
pip install -r requirements.txt
pytest
```

To use xdist locally, run `pytest -n 3`.

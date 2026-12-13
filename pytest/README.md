# pytest

Split pytest test files across parallel jobs and send results to Test Engine without a test collector. See also the [test collector](../pytest-collector/) and [OpenTelemetry](../pytest-otel/) setups.

## How it works

This example:

- Splits test files across two jobs with `bktest run`.
- Reads the JUnit XML report and uploads its results with `bktest`. The Tests Buildkite plugin enables uploads.

`bktest` runs the `pytest` on your `PATH`, so activate your virtual environment before `bktest run`. Plain `pytest` doesn't add the current directory to the import path the way `python -m pytest` does, so [pytest.ini](pytest.ini) sets `pythonpath = .`.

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

### Test Scheduler pool

For Test Scheduler, copy `Plan pytest pool` and [pool-workers.yml](./pool-workers.yml), then [adapt the pair](../docs/test-scheduler-pools.md). `bktest pool run` starts a fresh pytest process for each batch, and `bktest` uploads each batch's results. The Tests Buildkite plugin enables uploads.

```yaml
- label: ":pytest: Plan pytest pool"
  key: pytest-pool-plan
  commands:
    - cd pytest
    # Planning can collect individual tests from files flagged by Test Engine.
    - pip install -r requirements.txt
    - unset BUILDKITE_TEST_ENGINE_API_ACCESS_TOKEN
    - bktest pool plan --pool-lease-max-attempts 2 --pipeline-upload pool-workers.yml
  plugins:
    - tests#v1.3.0:
        test-runner: pytest
        test-file-pattern: "tests/**/test_*.py"
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: pytest
```

### What to change

- **Directory:** change `cd pytest` and the mise plugin's `dir` to the directory with your `requirements.txt`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin. Keep `--pipeline-upload` relative to that directory.
- **Pool worker template:** change the same directory and test file pattern in [pool-workers.yml](pool-workers.yml).
- **Without mise:** remove the mise plugin and install Python on the agent.
- **Test files:** limit `test-file-pattern` to your test directory so `bktest` doesn't pick up tests in virtual environments. The example's `tests/**/test_*.py` misses `*_test.py` files, which `bktest` matches by default.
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

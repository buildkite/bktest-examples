# pytest tag filters

Split pytest tests with an execution tag, such as `component:frontend`, across parallel jobs. See the [pytest collector setup](../pytest-collector/) for unfiltered runs.

## How it works

This example:

- Discovers individual tests that match the tag filter and splits them across two jobs with `bktest run`.
- Uses the Python test collector to filter tests and upload results. Install [`buildkite-test-collector`](requirements.txt) and mark tests with `@pytest.mark.execution_tag("component", "frontend")`, as in [test_pilot_profile.py](tests/test_pilot_profile.py).

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":pytest: pytest (tag filters)"
  key: pytest-tag-filters
  parallelism: 2
  commands:
    - cd pytest-tag-filters
    - pip install -r requirements.txt
    - bktest run
  plugins:
    - tests#v1.3.0:
        test-runner: pytest
        test-file-pattern: "tests/**/test_*.py"
        tag-filters: "component:frontend"
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: pytest-tag-filters
```

### What to change

- **Directory:** change `cd pytest-tag-filters` and the mise plugin's `dir` to the directory with your `requirements.txt`. If it's at the repository root, remove the `cd` command and the mise plugin's `dir` option, but keep the plugin.
- **Without mise:** remove the mise plugin and install Python on the agent.
- **Test files:** set `test-file-pattern` to match only your pytest tests.
- **Tag filter:** set `tag-filters` to one `key:value` pair. If `bktest` falls back to a local split, it runs all tests in the matched files. Tag filters don't work with Test Scheduler pools.
- **Location prefix:** don't set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` for pytest. The Python test collector ignores it, so selectors won't match.
- **Upload method:** keep `upload-results: false` to avoid uploading results twice.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use Python from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
pip install -r requirements.txt
pytest --tag-filters component:frontend
```

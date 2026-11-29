# pytest tag filters

Run only the pytest tests with an execution tag, such as `component:frontend`, split across parallel jobs with bktest.

## Pipeline

Copy the `pytest (tag filters)` step from [pipeline.yml](../.buildkite/pipeline.yml) and [adapt it](../README.md#adapt-a-step). Set `tag-filters` to the tag to run. bktest applies the filter through the Python test collector, so the collector is required.

## Test collector

Add `buildkite-test-collector` to your test dependencies, as in [requirements.txt](./requirements.txt), and tag your tests:

```python
import pytest

from blog import profile_path


@pytest.mark.execution_tag("component", "frontend")
def test_blog_profile_links_to_the_user():
    assert profile_path("ada") == "/users/ada"
```

See [execution tags](https://buildkite.com/docs/pipelines/configure/tests/test-collection/python-collectors#pytest-collector-upload-custom-tags-for-test-executions).

## Run locally

Use Python from `mise.toml` and run these commands from this directory. Running pytest directly runs every test; only bktest applies the filter.

```bash
pip install -r requirements.txt
pytest
```

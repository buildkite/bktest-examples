# Example README template

Write each example README in this shape. Use the [RSpec README](../rspec/README.md) as a model.

````markdown
# <Runner or setup>

<One sentence on what this example does.> <Links to related setups, if any.>

## How it works

This example:

- <How the tests run and split.>
- <What uploads the results.>

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
<The step from .buildkite/pipeline.yml, exactly, without the group's indentation.>
```

### What to change

- **Directory:** <Which paths to change. With mise at the repository root, say to remove the `cd` command and the mise plugin's `dir` option, but keep the plugin.>
- **Without mise:** remove the mise plugin and install <runtime> on the agent.
- **Test files:** set `test-file-pattern` to match only your <runner> tests.
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the test working directory relative to the repository root, or omit it at the root.
- **Results:** <Where to set the report path.>
- **Upload method:** <Which setting prevents duplicate uploads.>
- **Client version:** set `client-version` to a plain version, such as `"<default>"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

<Where to run the commands, and whether they upload results.>

```bash
<The runner's usual command.>
```

## Limits

<Optional. Constraints of this setup.>
````

Include only the settings that apply. Link config files, manifests, and pool worker templates instead of pasting them. For an example with several steps, show each step and say when to use it.

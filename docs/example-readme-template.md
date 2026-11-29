# Example README template

Write each example README in this shape. [Go](../go/README.md) is a finished one.

````markdown
# <Runner or setup>

<One sentence on what this example does.> <Links to related setups, if any.>

## How it works

This example:

- <How the tests run and split.>
- <What uploads the results.>

## Pipeline step

Copy this step into your pipeline:

```yaml
<The step from .buildkite/pipeline.yml, exactly, without the group's indentation.>
```

### What to change

- **<Setting>:** <What to change, and when.>
- **Client version:** set `client-version` to a plain version, such as `"<default>"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

<Where to run the commands, and whether they upload results.>

```bash
<The runner's usual command.>
```

## Limits

<Optional. Constraints of this setup.>
````

Link the [example notes](example-notes.md) instead of repeating them. Link config files, manifests, and pool worker templates instead of pasting them. For an example with several steps, show each step and say when to use it.

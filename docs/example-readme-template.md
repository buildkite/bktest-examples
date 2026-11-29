# Example README template

Use [Go](../go/README.md) as a finished example. Replace the placeholders below and omit sections marked optional when they don't apply.

````markdown
# <Runner or setup name>

<Say what the reader can do with this example in one sentence. Link related setups here if they exist.>

## How it works

This example:

- <Say how the tests run or split.>
- <Say what uploads the results to Test Engine.>

## Pipeline step

Copy this step into your pipeline's `steps` list:

```yaml
<Paste the step from .buildkite/pipeline.yml. Remove the surrounding group indentation only.>
```

### What to change

<List only what readers need to adapt: paths, authentication, or runner settings. Link manifests, collector config, and pool worker templates instead of pasting them. If the example has multiple steps, show each one verbatim and say when to use it.>

## Run locally

<Say where to run the commands and whether they upload results.>

```bash
<Run the tests with the runner's usual command.>
```

## Limits

<Optional: note constraints that affect this setup. Link shared notes instead of repeating them.>
````

Link to the relevant [shared notes](example-notes.md) for OpenTelemetry, Test Scheduler pools, or OIDC token lifetime. Follow the voice guidance in [AGENTS.md](../AGENTS.md).

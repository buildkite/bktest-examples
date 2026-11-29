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

- <List only what readers need to adapt: paths, authentication, or runner settings. If readers can skip mise, say which tools to install instead. Link manifests, collector config, and pool worker templates instead of pasting them. If the example has multiple steps, show each one verbatim and say when to use it.>
- `client-version` pins the Test Engine Client version. This repository sets `BKTEST_VERSION` to test other releases. In your pipeline, you can use a plain version, such as `client-version: "3.7.0"`.

## Run locally

<Say where to run the commands and whether they upload results.>

```bash
<Run the tests with the runner's usual command.>
```

## Limits

<Optional: note constraints that affect this setup. Link shared notes instead of repeating them.>
````

Keep the version note when the step sets `client-version`, and use the step's default in the plain version example. Link to the relevant [shared notes](example-notes.md) for OpenTelemetry, Test Scheduler pools, or OIDC token lifetime. Follow the voice guidance in [AGENTS.md](../AGENTS.md).

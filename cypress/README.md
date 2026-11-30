# Cypress

Split Cypress specs across parallel jobs and send results to Test Engine with the JavaScript test collector.

## How it works

This example:

- Splits specs across two jobs with `bktest run`. The Docker plugin mounts the agent's `bktest` binary into the Linux container, so use Linux agents.
- Uploads results with the reporter in [cypress.config.js](cypress.config.js). Install the packages in [package.json](package.json). `bktest` doesn't read the results, so it can't retry or mute tests.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":cypress: Cypress"
  key: cypress
  parallelism: 2
  commands:
    - cd cypress
    - CYPRESS_INSTALL_BINARY=0 npm ci
    - bktest run
  env:
    BUILDKITE_ANALYTICS_LOCATION_PREFIX: cypress
  plugins:
    - tests#v1.3.0:
        test-runner: cypress
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - docker#v5.14.0:
        image: cypress/included:16.4.0
        entrypoint: ""
        shell: ["/bin/bash", "-e", "-c"]
        expand-volume-vars: true
        volumes:
          - "$$BUILDKITE_TEST_ENGINE_CLIENT_PATH:/usr/local/bin/bktest:ro"
        propagate-environment: true
```

### What to change

- **Directory:** change `cd cypress` to the directory with your `package.json`, or remove it at the repository root.
- **Location prefix:** set `BUILDKITE_ANALYTICS_LOCATION_PREFIX` to the test working directory relative to the repository root, or omit it at the root.
- **Test files:** set `test-file-pattern` to match only your Cypress tests.
- **Docker image:** match the image tag to the Cypress version in [package.json](package.json). `CYPRESS_INSTALL_BINARY=0` skips downloading the binary because the image supplies it.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Install [Cypress's system dependencies](https://docs.cypress.io/app/get-started/install-cypress#Linux-Prerequisites), then use Node.js from [mise.toml](mise.toml) in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
npm ci
npm test
```

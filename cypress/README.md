# Cypress

Split Cypress specs across parallel jobs with bktest. The JavaScript test collector sends results to Test Engine.

## Pipeline

Copy the `Cypress` step from [pipeline.yml](../.buildkite/pipeline.yml) and [adapt it](../README.md#adapt-a-step). bktest doesn't read Cypress results, so the collector is the only way to upload them, and bktest can't retry or mute tests.

The step runs in the `cypress/included` Docker image, which supplies Cypress and its Linux dependencies. Match the image tag to the Cypress version in [package.json](./package.json) because `CYPRESS_INSTALL_BINARY=0` makes Cypress use the binary from the image.

## Test collector

Add `buildkite-test-collector` and keep the reporter from [cypress.config.js](./cypress.config.js). See [Cypress](https://buildkite.com/docs/pipelines/configure/tests/test-collection/javascript-collectors#configure-the-test-framework-cypress).

## Run locally

Install [Cypress's system dependencies](https://docs.cypress.io/app/get-started/install-cypress#Linux-Prerequisites), then use Node from `mise.toml` in this directory:

```bash
npm ci
npm test
```

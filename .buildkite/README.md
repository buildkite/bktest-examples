# Maintain the Test Engine examples

## Test a Test Engine Client release

Create a build in the [examples pipeline](https://buildkite.com/buildkite/bktest-examples) using the Buildkite API or UI. Set `BKTEST_VERSION` to the release version and `VERIFY_RESULTS=true`. The pool examples require version 3.7.0 or later.

## Test a test collector release

Update the collector version in the manifests and lockfiles for every example that uses it. Push the branch, then create an API or UI build for the changed commit with `VERIFY_RESULTS=true`.

## Bump the default client version

Run `rg --hidden -l 'BKTEST_VERSION:-'` from the repository root. Update every version default it finds, including the pipeline, README steps, pool worker templates, and [failure demo](failures.yml). Verify the change without setting `BKTEST_VERSION` so the build uses the new default.

## Add an example

1. Follow the layout in [AGENTS.md](../AGENTS.md) and start from the closest example. Give each test a unique name for the shared suite.
1. Add the step to [pipeline.yml](pipeline.yml) and copy it verbatim into the [example README](../docs/example-readme-template.md).
1. Add the example to the [runner table](../README.md#choose-an-example) and add expected counts under the step key in [expected-results.json](expected-results.json).
1. Create an API or UI build with `VERIFY_RESULTS=true` and check what Test Engine records.

## Read the verify verdict

Open **Verify Test Engine results** and look for `PASS` with zero examples unverified. The step runs on daily `main` builds and opted-in API or UI builds, not on PR builds.

`OK` means the recorded counts match. `NOT RUN` means the expected step is absent. `FALLBACK` means a pool worker split tests locally instead of using Test Scheduler. `MISSING`, `MISMATCH`, and `DUPLICATE` mean the recorded results differ from expectations.

Compare the recorded results with the example's tests before updating `expected-results.json`. Don't raise counts to hide duplicates.

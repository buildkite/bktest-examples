# Maintain the Test Engine examples

## Test a Test Engine Client release

Create a build in the [examples pipeline](https://buildkite.com/buildkite/bktest-examples) using the Buildkite API or UI. Set `BKTEST_VERSION` to the release version and `VERIFY_RESULTS=true`. The pool examples require version 3.7.0 or later.

Also create a build in the [failure demo pipeline](https://buildkite.com/buildkite/bktest-examples-failures) with the same `BKTEST_VERSION`. Expect it to fail: Repairs fails on every attempt, Forecast passes on retry, and Flight test fails on odd build numbers.

## Test a test collector release

Update the collector version in the manifests and lockfiles for every example that uses it. Push the branch, then create an API or UI build for the changed commit with `VERIFY_RESULTS=true`.

## Bump the default client version

Run `rg --hidden -nF '3.7.0'` from the repository root. Update the version defaults and the “such as” examples, but keep “3.7.0 or later” minimums as they are. Recheck any description of 3.7.0 behavior against the new release before changing it. Then verify without setting `BKTEST_VERSION`.

## Add an example

1. Follow the layout in [AGENTS.md](../AGENTS.md) and start from the closest example. Give each test a unique name for the shared suite.
1. Add the step to [pipeline.yml](pipeline.yml) and copy it verbatim into the [example README](../docs/example-readme-template.md).
1. Add the example to the [runner table](../README.md#choose-an-example) and add expected counts under the step key in [expected-results.json](expected-results.json).
1. Add planner steps and other steps that don't upload results to `NO_RESULTS` in [verify-results.py](verify-results.py). Map keyless pool worker labels to their expected-results keys in `POOL_WORKERS`.
1. Create an API or UI build with `VERIFY_RESULTS=true` and check what Test Engine records.

## Read the verify verdict

Open **Verify Test Engine results** and look for `PASS` with zero examples unverified. The step runs on daily `main` builds and opted-in API or UI builds, not on PR builds.

The step uses a [Buildkite workload identity](https://buildkite.com/docs/apis/workload-identity-federation/buildkite-agents) scoped to the examples pipeline and suite, with `read_builds`, `read_suites`, and `read_build_logs`.

The verifier requires every command job except **Verify Test Engine results** to have started and finished. It waits for the total number of recorded executions, then compares counts by result type.

To check a build locally, use Python 3.9 or later and an API token with the same scopes. From the repository root, replace `1349` with the build number:

```sh
export BUILDKITE_API_TOKEN=...
python3 .buildkite/verify-results.py 1349
```

| Line | Meaning |
| --- | --- |
| `OK` | The recorded counts match for this example. |
| `NOT RUN` | The expected step didn't run. |
| `FALLBACK` | The Test Engine Client split tests locally instead of using a server plan. |
| `WAIT` | The verifier hasn't seen the expected total yet or couldn't read the results. |
| `MISSING` | No executions were recorded for this example. |
| `MISMATCH` | Some executions were recorded, but an expected result type is short. The total can still match, for example when a test is recorded as pending instead of skipped. |
| `DUPLICATE` | All expected results are present, plus extras. |
| `PASS` / `FAIL` | The verifier exits with 0 / 1. |
| Other errors | The verifier couldn't complete and exits with 2. |

Compare the recorded results with the example's tests before updating `expected-results.json`. Don't raise counts to hide duplicates.

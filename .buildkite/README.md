# Maintain the Test Engine examples

## Test a Test Engine Client release

Create a build in the [examples pipeline](https://buildkite.com/buildkite/bktest-examples) using the Buildkite API or UI. Build `main` at `HEAD`, or select the branch and commit under test. Set `BKTEST_VERSION` to the release version, such as `3.7.0`, and set `VERIFY_RESULTS=true`. The pool examples require version 3.7.0 or later.

Also build the same branch and commit in the [failure demo pipeline](https://buildkite.com/buildkite/bktest-examples-failures) with the same `BKTEST_VERSION`. Don't set `VERIFY_RESULTS` for this build. Repairs fails on every attempt, Forecast passes on retry, and Flight test fails on odd build numbers and passes on even ones. Setup, authentication, and upload errors aren't intended failures.

## Test a test collector release

Find every example that uses a collector, including OpenTelemetry variants. From the repository root, run:

```sh
rg 'buildkite[-_]test[-_]collector|com\.buildkite\.test-collector-android|test-collector-swift' -g Gemfile -g package.json -g requirements.txt -g '*.gradle.kts' -g Package.swift -g project.pbxproj
```

Update the version in each example that uses the collector you're testing:

- **Ruby:** edit `Gemfile`, then run `bundle lock --update buildkite-test_collector --conservative`.
- **JavaScript:** run `npm install --save-dev --save-exact --package-lock-only buildkite-test-collector@VERSION` to update `package.json` and `package-lock.json`.
- **Python:** edit the pin in `requirements.txt`, keeping any extras. There's no lockfile.
- **Swift:** edit the pin and regenerate `Package.resolved` with `swift package resolve` for SwiftPM or `xcodebuild -resolvePackageDependencies -project SwiftXCUITest.xcodeproj` for XCUITest.
- **Gradle:** edit the plugin version in the root `build.gradle.kts`. There's no lockfile to update.

Push the branch, then create an API or UI build for the changed commit with `VERIFY_RESULTS=true`.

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

The verifier doesn't check versions. To confirm the client version, open **Installing Test Engine Client** in a job log. Each example's manifest or lockfile sets its collector version.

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

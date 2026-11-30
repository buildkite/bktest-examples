# XCUITest on macOS

Build an Xcode project once, then split its UI test classes across Macs. For Swift package tests, see the [SwiftPM XCTest example](../swift-xctest/README.md).

## How it works

This example:

- Runs [bin/build](bin/build) to save the test products and class list. `bktest run` assigns classes to two jobs, and [bin/test](bin/test) runs them without rebuilding.
- Sends results through the [OpenTelemetry relay](../docs/example-notes.md#opentelemetry) with Swift test collector 2.0.0-beta.5. Link it into your UI test target and keep the `TEST_RUNNER_` forwarding in `bin/test`. Your Buildkite organization must have OTLP ingestion enabled.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline steps

Copy both steps into your pipeline. The build step runs first and uploads the archive:

```yaml
- label: ":swift: XCUITest build and discover"
  key: swift-xcuitest-build
  commands:
    - swift-xcuitest/bin/build
  agents:
    queue: swift-macos-15-xcode-26-2
  artifact_paths: swift-xcuitest/artifacts/tests.tar.gz
```

The shard jobs run after the build. Each downloads and extracts the archive, then runs its assigned UI test classes:

```yaml
- label: ":swift: XCUITest shard %n"
  key: swift-xcuitest-shards
  parallelism: 2
  commands:
    - buildkite-agent artifact download swift-xcuitest/artifacts/tests.tar.gz . --step swift-xcuitest-build
    - tar -xzf swift-xcuitest/artifacts/tests.tar.gz -C swift-xcuitest/artifacts
    - bktest run
  env:
    BUILDKITE_TEST_ENGINE_SELECTOR_FILE: swift-xcuitest/artifacts/selectors.txt
    BUILDKITE_TESTS_OTLP_RELAY: "true"
    BUILDKITE_TESTS_OTLP_RELAY_BATCHING: "true"
  plugins:
    - tests#v1.3.0:
        test-runner: custom
        test-cmd: swift-xcuitest/bin/test {{testExamples}}
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
  depends_on: swift-xcuitest-build
  agents:
    queue: swift-macos-15-xcode-26-2
  artifact_paths:
    - swift-xcuitest/artifacts/results.xcresult/**/*
```

### What to change

- **Project:** update the `bin/build` command and `test-cmd` to point to your copies of the scripts. Set the project or workspace, shared scheme, and test plan in `bin/build`. To change the simulator, set `XCUITEST_DESTINATION` in both jobs.
- **Paths:** update both `artifact_paths` entries (the archive and `.xcresult`), the `artifact download` path, both paths in the `tar` command, and `BUILDKITE_TEST_ENGINE_SELECTOR_FILE`. Keep them in sync with the scripts.
- **Queue:** set `agents.queue` in both steps to your macOS queue. Use the same Xcode version and simulator architecture on all jobs, with `jq` installed.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use a Mac with Xcode 26.2 and an iPhone 17 simulator. Run these commands in this directory. Local runs don't start the relay. Without an upload token, they don't upload results.

```bash
bin/build
bin/test ExampleAppUITests/LaunchTests ExampleAppUITests/StatusTests
```

## Limits

Use a test plan with exactly one configuration, and enable it. Keep `PRODUCT_NAME` equal to the test target name so timing selectors match `Target/Class`. `bktest` can't retry or mute tests because it doesn't read the results.

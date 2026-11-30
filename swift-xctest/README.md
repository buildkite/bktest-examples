# SwiftPM XCTest

Run a Swift package's XCTest tests on Linux and send results to Test Engine without `bktest`.

## How it works

This example:

- Runs only XCTest with `swift test --disable-swift-testing`. Add `BuildkiteTestCollector` to your test target as in [Package.swift](Package.swift).
- Uploads results directly with the Swift test collector. The [XCUITest example](../swift-xcuitest/README.md) uses the 2.0 beta collector to send results through the OpenTelemetry relay instead.
- Uses the Tests Buildkite plugin for the upload token without installing `bktest`. The plugin still requires `test-runner`.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline step

Copy this step into your pipeline:

```yaml
- label: ":swift: Swift: XCTest (test-collector-swift)"
  key: swift-xctest
  commands:
    - cd swift-xctest
    - swift test --disable-swift-testing
  env:
    BUILDKITE_ANALYTICS_TAGS: '{"test.framework.name":"xctest","language.name":"swift"}'
  plugins:
    - tests#v1.3.0:
        test-runner: custom
        upload-results: false
        install-client: false
    - docker#v5.14.0:
        image: "swift:6.4.3-noble"
        propagate-environment: true
```

### What to change

- **Directory:** change `cd swift-xctest` to the directory with your `Package.swift`.
- **Docker image:** use an image with the Swift version your package needs.

## Run locally

Use Swift 6.4.3 and run this command in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
swift test --disable-swift-testing
```

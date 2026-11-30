# SwiftPM XCTest

Run a Swift package's XCTest tests on Linux and send results to Test Engine without bktest.

## How it works

- `swift test --disable-swift-testing` runs only XCTest. Add `BuildkiteTestCollector` to your test target as in [Package.swift](Package.swift).
- The Swift test collector 0.6.0 uploads results directly. The [XCUITest example](../swift-xcuitest/README.md) uses the 2.0 beta to send results through the OpenTelemetry relay instead.
- The Tests Buildkite plugin supplies the upload token without installing bktest. `test-runner: custom` is there only because the plugin requires a runner.

See the [example notes](../docs/example-notes.md) for upload methods and OIDC token lifetime.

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

# Split Android JVM unit tests across Buildkite jobs

Discover Android JVM test classes with Gradle once, then split them across parallel jobs with bktest's custom runner. The Android test collector sends results to Test Engine.

## Pipeline

Copy the `Discover JVM tests` and `Android` steps from [pipeline.yml](../.buildkite/pipeline.yml) and [adapt them](../README.md#adapt-a-step). Discovery dry-runs `testDebugUnitTest` in every module and saves the class lists as artifacts. The Docker plugin mounts `buildkite-agent` so each shard can download those artifacts and mounts `bktest` to split the classes inside the Android SDK container.

```yaml
- label: ":android: Discover JVM tests"
  key: android-discover
  commands:
    - cd android
    - ./gradlew --no-configuration-cache splitTests -PdiscoverTests
  plugins:
    - docker#v5.14.0:
        image: ghcr.io/cirruslabs/android-sdk:36@sha256:f9b3ea9ed2b5fc9522adae82c7b4622ab7aa54207ef532c8e615a347dca08f31
  artifact_paths:
    - android/**/build/test-selectors/*.txt

- label: ":android: Android"
  key: android
  parallelism: 2
  commands:
    - buildkite-agent artifact download "android/*/test-selectors/*.txt" . --step android-discover
    - cd android
    - bktest run
  env:
    BUILDKITE_TEST_ENGINE_SELECTOR_FILE: build/test-selectors/all.txt
  plugins:
    - tests#v1.3.0:
        test-runner: custom
        test-cmd: "./gradlew --no-configuration-cache --continue splitTests -PtestClasses='{{testExamples}}'"
        upload-results: false
        client-os: linux
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - docker#v5.14.0:
        image: ghcr.io/cirruslabs/android-sdk:36@sha256:f9b3ea9ed2b5fc9522adae82c7b4622ab7aa54207ef532c8e615a347dca08f31
        mount-buildkite-agent: true
        expand-volume-vars: true
        volumes:
          - "$$BUILDKITE_TEST_ENGINE_CLIENT_PATH:/usr/local/bin/bktest:ro"
        propagate-environment: true
  depends_on: android-discover
```

Keep `client-os: linux` so the Tests plugin downloads the client for the container. Set `client-arch` if the container and agent architectures differ.

## Test collector

Use JDK 17 or later, Android SDK 36, and Gradle 9.6.0 or later. Copy [test-splitting.gradle.kts](./test-splitting.gradle.kts) to your project root and add `apply(from = "test-splitting.gradle.kts")` to the root `build.gradle.kts`.

Declare collector plugin 0.4.1 once in the root build file:

```kotlin
// build.gradle.kts
plugins {
    id("com.buildkite.test-collector-android.unit-test-collector-plugin") version "0.4.1" apply false
}
```

Then apply it without a version in each module with tests, as in [app/build.gradle.kts](./app/build.gradle.kts). See [Android](https://buildkite.com/docs/pipelines/configure/tests/test-collection/android-collectors#android).

To split another variant, pass the same `-PsplitTestTask`, such as `-PsplitTestTask=testDemoDebugUnitTest`, to both Gradle commands. For Kotlin or Java projects without Android, see the [Kotlin and Java example](../gradle-jvm/README.md).

## Limits

- Only JVM `Test` tasks, not instrumented tests. Use a separate step and test suite for each variant.
- Splits whole outer classes or suites, including nested, parameterized, and factory tests.
- Binary class names must be unique across modules, with no whitespace, apostrophes, or `*`.
- Disabled, skipped, and empty tasks add no classes. Missing owners and skipped assigned tasks fail the job.
- New classes use default timings until history appears, which can take about an hour.
- bktest doesn't read results from this step, so it can't retry or mute tests. Gradle failures fail the job.
- Every job configures and compiles. Keep `--no-configuration-cache`; test tasks always rerun.
- Discovery and Docker add overhead. Measure before expecting a speedup, and watch for order-dependent tests.

## Run locally

Use JDK 17 and Android SDK 36 in this directory. Replace the class name with one from discovery:

```bash
./gradlew --no-configuration-cache splitTests -PdiscoverTests
./gradlew --no-configuration-cache --continue splitTests -PtestClasses="com.buildkite.examples.ParcelRouteTest"
```

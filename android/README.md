# Android JVM unit tests

Discover Android JVM test classes once, then split them across parallel jobs. For projects without Android, see the [Gradle JVM example](../gradle-jvm/README.md).

## How it works

This example:

- Discovers classes with `testDebugUnitTest` in [test-splitting.gradle.kts](test-splitting.gradle.kts). The `bktest` custom runner splits them across two jobs.
- Uploads results with the Android test collector. Declare the plugin version in the [root build file](build.gradle.kts) with `apply false`, then apply it without a version in each test module, as in [app/build.gradle.kts](app/build.gradle.kts).

See the [example notes](../docs/example-notes.md) for shared settings and limits.

## Pipeline steps

Copy both steps into your pipeline. The discovery step lists the test classes and uploads the selector files:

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
```

The shard jobs run after discovery. Each downloads the selectors and runs its assigned classes in the Android SDK container:

```yaml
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

### What to change

- **Directory:** change `cd android` in both steps, or remove it at the repository root. Copy the splitting script into your Gradle root and apply it from the root build file.
- **Selector paths:** update the project prefix in `artifact_paths` and `artifact download`. At the repository root, use `"**/build/test-selectors/*.txt"` in `artifact_paths` and `"*/test-selectors/*.txt"` in `artifact download`. Keep the quotes so YAML doesn't read a leading `*` as an alias. Keep `BUILDKITE_TEST_ENGINE_SELECTOR_FILE` pointed at the downloaded `all.txt`, relative to the Gradle root. If you rename the discovery step's `key`, update `--step` and `depends_on` to match.
- **SDK and variant:** use the same SDK image in both steps. For another variant, pass the same `-PsplitTestTask` to both Gradle commands. Keep `client-os: linux` for the container.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use JDK 17, Android SDK 36, and the [Gradle 9.9.3 wrapper](gradle/wrapper/gradle-wrapper.properties). Run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
./gradlew --no-configuration-cache splitTests -PdiscoverTests
./gradlew --no-configuration-cache --continue splitTests -PtestClasses="com.buildkite.examples.KiteParadeRouteTest"
```

## Limits

This example splits JVM unit tests, not instrumented tests. `bktest` can't retry or mute tests because it doesn't read the results.

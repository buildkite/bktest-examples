# Kotlin and Java with Gradle

Discover Kotlin and Java test classes once, then split them across parallel jobs.

## How it works

- [test-splitting.gradle.kts](test-splitting.gradle.kts) discovers classes for Gradle's `test` task, as set in [gradle.properties](gradle.properties). The bktest custom runner splits the classes across two jobs.
- The Android test collector's Gradle plugin uploads results from the JUnit Platform. Declare the plugin version in the [root build file](build.gradle.kts) with `apply false`, then apply it without a version in the [Kotlin](kotlin/build.gradle.kts) and [Java](java/build.gradle) modules.

See the [example notes](../docs/example-notes.md) for upload methods and OIDC token lifetime.

## Pipeline steps

Copy both steps into your pipeline. The discovery step lists test classes and uploads the selector files without reporting test results:

```yaml
- label: ":gradle: Discover Kotlin / Java tests"
  key: gradle-jvm-discover
  commands:
    - cd gradle-jvm
    # With a token, the collector would upload every discovered test as skipped.
    - unset BUILDKITE_ANALYTICS_TOKEN
    - ./gradlew --no-daemon --no-configuration-cache splitTests -PdiscoverTests
  plugins:
    - mise#v1.1.6:
        dir: gradle-jvm
  artifact_paths:
    - gradle-jvm/**/build/test-selectors/*.txt
```

The shard jobs run after discovery. Each downloads the selectors and runs its assigned classes:

```yaml
- label: ":gradle: Kotlin / Java"
  key: gradle-jvm
  parallelism: 2
  commands:
    - buildkite-agent artifact download "gradle-jvm/*/test-selectors/*.txt" . --step gradle-jvm-discover
    - cd gradle-jvm
    - bktest run
  env:
    BUILDKITE_TEST_ENGINE_SELECTOR_FILE: build/test-selectors/all.txt
  plugins:
    - tests#v1.3.0:
        test-runner: custom
        test-cmd: "./gradlew --no-daemon --no-configuration-cache --continue splitTests -PtestClasses='{{testExamples}}'"
        upload-results: false
        client-version: "${BKTEST_VERSION:-3.7.0}"
    - mise#v1.1.6:
        dir: gradle-jvm
  depends_on: gradle-jvm-discover
```

### What to change

- **Directory:** change `cd gradle-jvm` and the mise plugin's `dir` in both steps. Copy the splitting script into your Gradle root and apply it from the root build file.
- **Selector paths:** update the project prefix in `artifact_paths` and `artifact download`. Keep `BUILDKITE_TEST_ENGINE_SELECTOR_FILE` pointed at the downloaded `all.txt`, relative to the Gradle root.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use JDK 17 from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
./gradlew --no-configuration-cache splitTests -PdiscoverTests
./gradlew --no-configuration-cache --continue splitTests -PtestClasses="com.buildkite.examples.jvm.CartTest"
```

## Limits

This example splits Gradle `Test` tasks by class. Class names must be unique across modules. bktest can't retry or mute tests because it doesn't read the results.

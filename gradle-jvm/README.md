# Kotlin and Java with Gradle

Discover Kotlin and Java test classes once, then split them across parallel jobs. For Android projects, see the [Android JVM example](../android/README.md).

## How it works

This example:

- Discovers classes for Gradle's `test` task with [test-splitting.gradle.kts](test-splitting.gradle.kts). The `bktest` custom runner splits them across two jobs.
- Uploads JUnit Platform results with the Android test collector's Gradle plugin. Declare the plugin version in the [root build file](build.gradle.kts) with `apply false`, then apply it without a version in the [Kotlin](kotlin/build.gradle.kts) and [Java](java/build.gradle) modules.

See the [example notes](../docs/example-notes.md) for shared settings and limits.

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

- **Directory:** change `cd gradle-jvm` and the mise plugin's `dir` in both steps. At the repository root, remove the `cd` commands and the mise plugin's `dir` options, but keep the plugin. Copy the splitting script into your Gradle root and apply it from the root build file.
- **Without mise:** remove the mise plugin and install JDK 17 on the agent.
- **Test task:** copy `splitTestTask=test` from [gradle.properties](gradle.properties), or set it to your modules' test task. The script defaults to Android's `testDebugUnitTest`.
- **Selector paths:** update the project prefix in `artifact_paths` and `artifact download`. At the repository root, use `"**/build/test-selectors/*.txt"` in `artifact_paths` and `"*/test-selectors/*.txt"` in `artifact download`. Keep the quotes so YAML doesn't read a leading `*` as an alias. Keep `BUILDKITE_TEST_ENGINE_SELECTOR_FILE` pointed at the downloaded `all.txt`, relative to the Gradle root. If you rename the discovery step's `key`, update `--step` and `depends_on` to match.
- **Client version:** set `client-version` to a plain version, such as `"3.7.0"`. This repository uses `BKTEST_VERSION` to test new releases.

## Run locally

Use JDK 17 from [mise.toml](mise.toml) and run these commands in this directory. Results don't upload without `BUILDKITE_ANALYTICS_TOKEN`.

```bash
./gradlew --no-configuration-cache splitTests -PdiscoverTests
./gradlew --no-configuration-cache --continue splitTests -PtestClasses="com.buildkite.examples.jvm.KiteKitChecklistTest"
```

## Limits

This example splits Gradle `Test` tasks by class. Class names must be unique across modules. `bktest` can't retry or mute tests because it doesn't read the results.

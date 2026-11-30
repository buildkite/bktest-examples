plugins {
    id("com.android.application") version "9.5.1" apply false
    id("com.buildkite.test-collector-android.unit-test-collector-plugin") version "0.4.1" apply false
}

apply(from = "test-splitting.gradle.kts")

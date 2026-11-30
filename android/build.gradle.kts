buildscript {
    dependencies {
        // AGP 9.5 defaults to Kotlin 2.2.10, which uses deprecated Gradle APIs.
        classpath("org.jetbrains.kotlin:kotlin-gradle-plugin:2.4.21")
    }
}

plugins {
    id("com.android.application") version "9.5.3" apply false
    id("com.buildkite.test-collector-android.unit-test-collector-plugin") version "0.4.1" apply false
}

apply(from = "test-splitting.gradle.kts")

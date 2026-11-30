plugins {
    id("com.android.application")
    id("com.buildkite.test-collector-android.unit-test-collector-plugin")
}

android {
    compileSdk = 36
    namespace = "com.buildkite.examples"

    defaultConfig {
        applicationId = "com.buildkite.examples"
        minSdk = 23
        targetSdk = 36
        versionCode = 1
        versionName = "1.0"
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

buildkiteTestAnalytics {
    tags["test.framework.name"] = "junit"
    tags["language.name"] = "kotlin"
}

dependencies {
    testImplementation("junit:junit:4.13.2")
}

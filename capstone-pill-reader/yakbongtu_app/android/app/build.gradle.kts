plugins {
    id("com.android.application")
    // Flutter Gradle 플러그인은 Android·Kotlin 플러그인 다음에 적용해야 한다.
    id("dev.flutter.flutter-gradle-plugin")
}

android {
    namespace = "kr.yakbongtu.app"
    compileSdk = flutter.compileSdkVersion
    // ndkVersion 은 Flutter 가 정한다(NDK 28.2). SDK Manager 에서 설치해 둔 것을 쓴다.

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    defaultConfig {
        applicationId = "kr.yakbongtu.app"
        minSdk = flutter.minSdkVersion
        targetSdk = flutter.targetSdkVersion
        versionCode = flutter.versionCode
        versionName = flutter.versionName
    }

    buildTypes {
        release {
            // 시연용: 디버그 키로 서명한다. 스토어 배포 전에 별도 서명 키로 바꿔야 한다.
            signingConfig = signingConfigs.getByName("debug")
        }
    }
}

kotlin {
    compilerOptions {
        jvmTarget = org.jetbrains.kotlin.gradle.dsl.JvmTarget.JVM_17
    }
}

flutter {
    source = "../.."
}

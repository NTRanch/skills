---
name: dev-kotlin-gradle-release-android-apps
description: "Build and release this side's Kotlin/Android projects in the ardor-companion shape: toolchain pins in the root build file (AGP 8.13.2, Kotlin 2.4.21, Gradle 8.14.4 wrapper, JDK 21 toolchain on a JVM 17 target), settings-level repositories under FAIL_ON_PROJECT_REPOS, application/library/pure-JVM module shapes, and the channel flavor discipline that keeps the QA module provably out of the shipped artifact. Use when asked to create, build, test, or produce a release artifact for a Kotlin/Android project in an NTRanch repo."
compatibility: "Requires the committed Gradle wrapper of the project under work and a JDK 21 toolchain visible to Gradle; the Android SDK on primo is at /opt/android-sdk. Builds on primo run through the heavy broker."
content_label: nsfw
metadata:
  domain: software-development
  language: kotlin
  content_label: adult
---

# Kotlin/Android Builds — Gradle (NTRanch side)

## Purpose

This side ships a Kotlin/Android companion app beside its Rust
servers. The worked example of record is ardor-companion on
primo — ~/.GH/NTRanch/ardor/ardor-companion — a three-module
Gradle build (an Android application, an Android library, and a
pure Kotlin/JVM module) whose build files state their own
toolchain reasoning in comments. This skill teaches creating,
building, testing, and producing a release artifact in that
shape. It teaches no other Android build shape, because none is
in evidence on this side.

## The toolchain pins (verified firsthand)

The root build file pins every version once, with `apply false`,
and modules apply plugins without restating versions:

```kotlin
plugins {
    id("com.android.application") version "8.13.2" apply false
    id("com.android.library") version "8.13.2" apply false
    id("org.jetbrains.kotlin.android") version "2.4.21" apply false
    id("org.jetbrains.kotlin.jvm") version "2.4.21" apply false
}
```

- AGP 8.13.2, Kotlin Gradle plugin 2.4.21, Gradle 8.14.4 (the
  committed wrapper's distribution), JDK 21 toolchain, JVM 17
  target. The root file's own comment names this the D-118
  pattern as proven on this estate's build host.
- The Kotlin pin is load-bearing, not a preference: the client
  module depends on kotlin-sdk 0.16.0, which ships Kotlin-2.4
  metadata an older Kotlin plugin cannot read. When a dependency
  carries newer metadata than the plugin, the plugin pin moves —
  and the move is recorded in the root file's comment, as here.
- There is **no version catalog** in the artefact of record:
  no catalog file exists anywhere in ardor-companion. Versions
  live in the root plugin block and dependency coordinates
  are written inline per module. Do not introduce a
  catalog as a side effect of unrelated work; that is a build
  refactor with its own name.
- Wrapper changes are executable changes: the wrapper is
  committed, builds run through the wrapper script from the
  project root, and a changed distribution URL is reviewed
  like changed code.

## Settings discipline

```kotlin
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}
```

Repositories are declared once, in settings, for both plugin
management and dependency resolution. A module build file that
declares its own repositories fails the build under
FAIL_ON_PROJECT_REPOS — that failure is the discipline working,
and the cure is declaring the repository in settings, never
weakening the mode.

## The three module shapes

- **Application** (`:app`): `com.android.application` +
  `org.jetbrains.kotlin.android`; carries the namespace,
  applicationId, SDK levels, flavors, and build types.
  ardor-companion: namespace and applicationId
  `ai.ntranch.ardor.demo`, compileSdk 36, minSdk 26,
  targetSdk 36, versionCode 1, versionName "0.1.0".
- **Android library** (`:qa`): `com.android.library` +
  `org.jetbrains.kotlin.android`; its own namespace
  (`ai.ntranch.ardor.qa`), compileSdk 36, minSdk 26. Libraries
  carry no applicationId and no version fields.
- **Pure Kotlin/JVM** (`:client`): `org.jetbrains.kotlin.jvm`
  only. It carries the explicit toolchain block the Android
  modules get from AGP:

  ```kotlin
  java {
      toolchain {
          languageVersion.set(JavaLanguageVersion.of(21))
      }
  }
  ```

  All three shapes target JVM 17 (`JvmTarget.JVM_17`,
  source/target compatibility 17). The host JDK is not the
  build's JDK: primo's `java` is JDK 25, and the toolchain
  block is what pins the client module to 21. Before blaming a
  build file, confirm the toolchain is visible:
  the wrapper's javaToolchains task, run in quiet mode.

## The channel flavor discipline (the release proof)

The application module declares one flavor dimension,
`channel`, with two flavors:

- **store** (default): the shipped shape. The QA library is
  **not a dependency of this flavor at all** — the dependency
  is flavor-scoped, `"qaImplementation"(project(":qa"))` — so
  the release artifact provably contains no companion surface.
- **qa**: the same app plus the companion module and its
  on-device battery, separated by `applicationIdSuffix = ".qa"`
  and `versionNameSuffix = "-qa"`. It is never submitted
  anywhere; the suffixes are what make a mix-up visible at a
  glance.

The proof surface is part of the shape: the store flavor's only
activity references nothing from the QA module, and the shipped
artifact is scanned for companion symbols and must come back
empty. A change that lets a QA symbol reach the store artifact
— a dependency moved to plain `implementation`, a shared source
set leaking a QA import — breaks the release's central claim,
and the scan is the gate that catches it. Run the scan; do not
assert the exclusion from the build files alone.

Version discipline: versionName follows development SemVer
(0.1.0 in the artefact); flavor suffixes extend it, never
replace it; versionCode moves only under a release decision.

## Test wiring

- The JVM module's tests are plain JUnit 4.13.2 in the
  module's test source set. Its interop test drives the real Rust server
  binary, and the paths arrive by environment, so the same
  build runs anywhere:

  ```
  ARDOR_BIN=<path to the server binary>
  ARDOR_SERVER_HOME_FIXTURE=<fixtures/server-home>
  then the wrapper's :client:test task
  ```

  The test task sets `testLogging` events (passed, failed,
  skipped) and `showStandardStreams` — a test result is the
  logged summary of an actual run, quoted exactly.
- The library module's JVM unit tests load fixtures from the
  project tree: its `testOptions.unitTests.all` block passes
  the fixtures directory as a system property resolved from
  `rootProject.projectDir`. Fixtures are read from the tree,
  never copied into the module.
- Test tasks by shape: `:client:test` (JVM),
  `:qa:testDebugUnitTest` (library unit tests),
  `:app:testStoreDebugUnitTest` (application unit tests, per
  flavor). Instrumented tests are not in evidence in the
  artefact of record and this skill does not invent them.

## Building and producing the artifact

Through the committed wrapper, from the project root:

```
:app:assembleStoreDebug     # the shipped shape, debug
:app:assembleQaDebug        # the QA shape
:app:assembleStoreRelease   # the release artifact
```

(each run through the committed wrapper from the project root)

- On primo these are heavy builds: they run through the primo
  heavy broker under a stable job id, never as ad-hoc shell
  builds competing with the fleet.
- The release build type in the artefact sets
  `isMinifyEnabled = false`. Do not enable minification as a
  drive-by: it changes the artifact's symbol surface, which is
  what the exclusion scan reads.
- Signing and submission are the Owner's acts. This skill
  produces the artifact and its exclusion proof; it does not
  sign, upload, or submit anything, and a produced artifact is
  not a released one.
- `gradle.properties` of record: build caching on,
  `-Xmx2g` JVM args, `kotlin.code.style=official`. The artefact
  also sets `android.useAndroidX=false` — it is a
  framework-views app. A module that adopts Compose flips that
  flag for itself; see the sibling skill
  dev-kotlin-compose-build-android-screens.

## Scope fences

- Gradle workflow only: no UI teaching (the Compose sibling
  owns screens), no CI service setup, no store submission.
- The shapes taught are the artefact's: three module kinds,
  one flavor dimension, pins in the root block. A project that
  needs a materially different shape says so in its own build
  files, and this skill is re-grounded before it is extended.
- A build result is a task outcome from an actual run. A build
  file that was written but not run has no result.

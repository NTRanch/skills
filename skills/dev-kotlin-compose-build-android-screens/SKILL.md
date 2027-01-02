---
name: dev-kotlin-compose-build-android-screens
description: "Build Jetpack Compose screens for this side's Android apps on the ardor-companion Gradle substrate: single-activity ComponentActivity with setContent, Compose BOM as the version source, the Kotlin Compose plugin at the pinned Kotlin version, Material 3, hoisted state, and the estate's machine-readable on-device proof discipline carried into semantics and Compose tests. Use when asked to create or change a Compose UI screen in a Kotlin/Android project in an NTRanch repo."
compatibility: "Requires a module built per dev-kotlin-gradle-release-android-apps (AGP 8.13.2, Kotlin 2.4.21, compileSdk 36) and the Android SDK on primo at /opt/android-sdk. Builds on primo run through the heavy broker."
content_label: nsfw
metadata:
  domain: software-development
  language: kotlin
  content_label: adult
---

# Compose Screens (NTRanch side)

## The premise, stated plainly

No shipped artefact on this side uses Compose yet, and this
skill does not pretend otherwise. The artefact of record,
ardor-companion, is the counterexample: its two activities are framework `Activity`
classes rendering programmatic `TextView`s, its
`gradle.properties` sets `android.useAndroidX=false`, and a
search of its tree finds no Compose dependency anywhere. That
minimalism is deliberate there — the companion's screens are
proof surfaces, not products.

This skill is the standard for the other case: when the task
is a real screen a person uses. It stands on the Gradle
substrate of the sibling skill
dev-kotlin-gradle-release-android-apps — same pins (AGP
8.13.2, Kotlin Gradle plugin 2.4.21, Gradle 8.14.4 wrapper,
compileSdk 36, minSdk 26) — and teaches the Compose layer
that substrate carries when a module opts in.

## Opting a module in

A Compose module differs from the companion's modules in
exactly these build-file moves:

- `android.useAndroidX=true` in gradle.properties (the
  companion's `false` is the framework-views setting; Compose
  is AndroidX).
- The Compose compiler comes from the Kotlin Compose plugin
  at the same pinned version as the Kotlin plugin — declared
  in the root block beside the other pins, applied in the
  module:

  ```kotlin
  id("org.jetbrains.kotlin.plugin.compose") version "2.4.21" apply false
  ```

- `buildFeatures { compose = true }` in the module's android
  block.
- Versions of the Compose libraries come from the Compose
  BOM, not from per-library pins — the estate's recorded BOM
  pin is 2024.10.00:

  ```kotlin
  implementation(platform("androidx.compose:compose-bom:2024.10.00"))
  implementation("androidx.compose.ui:ui")
  implementation("androidx.compose.material3:material3")
  implementation("androidx.activity:activity-compose")
  testImplementation(platform("androidx.compose:compose-bom:2024.10.00"))
  androidTestImplementation(platform("androidx.compose:compose-bom:2024.10.00"))
  androidTestImplementation("androidx.compose.ui:ui-test-junit4")
  debugImplementation("androidx.compose.ui:ui-test-manifest")
  ```

A scaffold in exactly this shape is kept with this skill's
authoring record; its compile state is whatever that record
says it is — read the record before quoting the scaffold as
proven. A BOM or plugin change is a pin change: it goes in
the root block with its reason, per the sibling skill.

## The screen shape

- **One activity.** A `ComponentActivity` whose `onCreate`
  calls `setContent` once. Navigation between screens is
  state inside the composition, not a second activity, until
  a requirement names one.
- **The app theme wraps the tree.** Material 3
  (`androidx.compose.material3`) with the app's colour scheme
  applied at the root composable; screens do not restyle the
  theme locally.
- **Stateless screens, hoisted state.** A screen composable
  takes its values and its event lambdas as parameters and
  holds no state of its own. State lives in the smallest
  owner that needs it: `remember { mutableStateOf(...) }`
  for composition-local state, a state holder or ViewModel
  only when state must survive configuration change or be
  shared across screens. A composable that both owns state
  and renders a screen is two responsibilities wearing one
  name — split it.
- **Contracts are explicit.** Event lambdas say what
  happened, not what to do (`onSaveClicked`, not
  `onButtonDoThing`); a screen never reaches past its
  parameters into a singleton, a repository, or another
  module. That is the same explicit-contract discipline the
  estate's servers are built under, applied to UI.
- **Lists are lazy.** `LazyColumn`/`LazyRow` with stable
  keys for anything whose size is not fixed and tiny; a
  plain `Column` of a hundred rows is a defect with a
  scrollbar.

## The proof discipline (this side's gate habit, in Compose)

The companion's QA battery renders one machine-readable
PASS/FAIL line per check, readable by `uiautomator dump`,
because this side proves app behaviour from outside the app.
Compose carries the same discipline through semantics:

- Interactive and result-bearing elements carry a
  `testTag` (Modifier.testTag) with a stable, documented
  name. A gate — human or scripted — addresses elements by
  tag, never by visible text that a copy edit can break.
- Screen-level results render as deterministic text: the
  same inputs produce the same rendered lines, in the same
  order. A screen whose result a script cannot read back is
  a screen this side cannot gate.
- **Test pairing:** plain JUnit tests for extracted logic
  (the companion's `:client` and `:qa` JVM suites are this
  side's executed examples of the logic half), and
  instrumented Compose tests (`createComposeRule`,
  `onNodeWithTag`) for the screens themselves. A screen with
  only a preview has no test.
- **A preview is not a run.** `@Preview` composables are a
  design aid. They prove nothing about the built app, and no
  report may cite one as evidence — evidence is a compiled
  artifact, a test run's logged outcome, or an on-device
  reading, per the estate's standing rule that a result is
  the outcome of an actual run.

## Building

Through the sibling skill's route: the committed wrapper,
the primo heavy broker, per-flavor tasks
(`:app:assembleStoreDebug` and kin). A Compose module in a
flavored app inherits the flavor discipline unchanged — UI
code is not an excuse to widen a dependency's scope, and the
store artifact's exclusion scan still governs what ships.

## Scope fences

- Screens only: build workflow, flavors, and release proof
  belong to the sibling skill; server and MCP content is out
  of scope entirely.
- Android only. Compose Multiplatform is not taught — no
  artefact on this side uses it, and the desktop target is a
  different commission when it exists.
- Framework-views work (the companion's own shape) is not
  converted on sight: an existing Activity/TextView surface
  stays as it is unless the task is to build a real screen.

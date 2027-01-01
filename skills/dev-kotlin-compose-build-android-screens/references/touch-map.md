# Touch map — dev-kotlin-compose-build-android-screens

A UI-authoring guidance skill for this side's Kotlin/Android
apps. It invokes the project's committed Gradle wrapper (via the
sibling skill's route); it starts no server and holds no state
of its own.

mcp_servers:
  - none (no MCP server is used)
mcp_tools:
  - none (no MCP tools are used)
binaries:
  - ./gradlew — the project wrapper (Gradle 8.14.4 in the artefact of record; run from the project root)
  - /opt/android-sdk — the Android SDK on primo the AGP build consumes
paths_read:
  - ~/.GH/NTRanch/ardor/ardor-companion/app/src/main/java/ai/ntranch/ardor/demo/MainActivity.kt — the framework-views proof surface the skill names as its counterexample, read verbatim this run
  - ~/.GH/NTRanch/ardor/ardor-companion/app/src/qa/java/ai/ntranch/ardor/demo/QaActivity.kt — the on-device battery and its machine-readable PASS/FAIL rendering discipline, read verbatim this run
  - ~/.GH/NTRanch/ardor/ardor-companion/app/build.gradle.kts — the application shape the Compose opt-in modifies, read verbatim this run
  - ~/.GH/NTRanch/ardor/ardor-companion/gradle.properties — useAndroidX=false, the framework-views setting the opt-in flips, read verbatim this run
  - the whole ardor-companion tree, searched this run: no Compose dependency or composable exists in it (the skill's premise rests on this negative)
paths_written:
  - undetermined: screen code and tests, written per task in the project under work; the skill itself writes nothing
processes_services:
  - none (no unit, process or port; Gradle builds on primo run through the heavy broker)
sibling_skills:
  - dev-kotlin-gradle-release-android-apps (the pair partner: the Gradle substrate this skill's modules stand on)
external_services:
  - none (no external service is called; dependency resolution uses the repositories the project's settings declare)

provenance:
  generated_from: firsthand verification on primo during authoring (both companion activities and the app build file read verbatim; the absence of Compose anywhere in the companion tree established by search; the Compose opt-in shape kept to the pinned toolchain the sibling skill verifies)
  sources: SKILL.md
  date: 2027-01-01
  verification: authored 2027-01-01 by Pax firsthand under the Owner's direct commission (main chat, 2027-01-01 03:00 PT); the scaffold compile state is recorded in the authoring record, not asserted here

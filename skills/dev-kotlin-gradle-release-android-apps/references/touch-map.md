# Touch map — dev-kotlin-gradle-release-android-apps

A build-workflow guidance skill for this side's Kotlin/Android
projects. It invokes the project's committed Gradle wrapper; it
starts no server and holds no state of its own.

mcp_servers:
  - none (no MCP server is used)
mcp_tools:
  - none (no MCP tools are used)
binaries:
  - the project wrapper script (Gradle 8.14.4 in the artefact of record; invoked from the project root, never by absolute path)
  - /opt/android-sdk — the Android SDK on primo the AGP build consumes
paths_read:
  - ~/.GH/NTRanch/ardor/ardor-companion/settings.gradle.kts — FAIL_ON_PROJECT_REPOS and the module list, read verbatim this run
  - ~/.GH/NTRanch/ardor/ardor-companion/build.gradle.kts — the root plugin pins and their D-118 comment, read verbatim this run
  - ~/.GH/NTRanch/ardor/ardor-companion/app/build.gradle.kts — application shape, channel flavors, flavor-scoped qa dependency, read verbatim this run
  - ~/.GH/NTRanch/ardor/ardor-companion/client/build.gradle.kts — pure-JVM shape, toolchain block, env-driven interop test wiring, read verbatim this run
  - ~/.GH/NTRanch/ardor/ardor-companion/qa/build.gradle.kts — library shape and fixture system-property wiring, read verbatim this run
  - ~/.GH/NTRanch/ardor/ardor-companion/gradle.properties — caching, JVM args, code style, useAndroidX=false, read verbatim this run
  - ~/.GH/NTRanch/ardor/ardor-companion/gradle/wrapper/gradle-wrapper.properties — the 8.14.4 distribution pin, read verbatim this run
paths_written:
  - undetermined: build files and artifacts, written per task in the project under work; the skill itself writes nothing
processes_services:
  - none (no unit, process or port; Gradle builds on primo run through the heavy broker)
sibling_skills:
  - dev-kotlin-compose-build-android-screens (the pair partner: screens on this skill's substrate)
external_services:
  - none (no external service is called; dependency resolution uses the repositories the project's settings declare)

provenance:
  generated_from: firsthand verification on primo during authoring (every build file of ardor-companion read verbatim; the absence of a version catalog and of any Compose dependency established by search of the tree)
  sources: SKILL.md
  date: 2027-01-01
  verification: authored 2027-01-01 by Pax firsthand under the Owner's direct commission (main chat, 2027-01-01 03:00 PT)

# Skill Card: dev-kotlin-gradle-release-android-apps

## Description: Build and release this side's Kotlin/Android projects in the ardor-companion shape: toolchain pins in the root build file (AGP 8.13.2, Kotlin 2.4.21, Gradle 8.14.4 wrapper, JDK 21 toolchain on a JVM 17 target), settings-level repositories under FAIL_ON_PROJECT_REPOS, application/library/pure-JVM module shapes, and the channel flavor discipline that keeps the QA module provably out of the shipped artifact.

This skill is ready for use within the Owner's estate.

## Owner — the Owner

### License/Terms of Use: Apache-2.0

## Use Case: Create, build, test, or produce a release artifact for a Kotlin/Android project in an NTRanch repo — module layout, flavor discipline, test wiring, and the artifact exclusion proof.

## Requirements / Dependencies:

- The project's committed Gradle wrapper (Gradle 8.14.4 in the artefact of record)
- A JDK 21 toolchain visible to Gradle; Android SDK at /opt/android-sdk on primo
- references/ in this skill (estate artefacts the facts rest on)

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified for agent use]

## Known Risks and Mitigations:

**Risk:** A QA/companion symbol leaks into the shipped artifact, breaking the release's exclusion claim

**Mitigation:** The skill teaches the flavor-scoped dependency as the only route and the artifact symbol scan as the gate — the exclusion is proven from the artifact, never asserted from the build files.

**Risk:** The Kotlin plugin pin drifts below a dependency's metadata version and the build fails opaquely

**Mitigation:** The skill names the mechanism (kotlin-sdk 0.16.0 ships Kotlin-2.4 metadata) and the cure: the pin moves, with the reason recorded in the root build file's comment.

**Risk:** A produced artifact is treated as a release

**Mitigation:** The skill fences signing and submission as the Owner's acts; its own end state is an unsigned artifact plus its exclusion proof.

## Reference(s):

- references/ in this skill

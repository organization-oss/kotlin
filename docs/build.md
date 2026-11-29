# Build options

| Option | Files | Command |
| --- | --- | --- |
| Maven XML | `pom.xml` | `mvn -q test` |
| Gradle Kotlin DSL | `build.gradle.kts`, `settings.gradle.kts` | `gradle test` |

Maven and Gradle compile the same `src/main/kotlin` and `src/main/java` trees.
The CI script runs Maven when available and Gradle when available.

Build formats such as XML, TOML, and Bazel live with the language repository;
they do not get their own repository.

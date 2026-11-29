# kotlin

Kotlin/JVM reference package: a superset of the Java `Answer` surface. It
reuses the Java implementation and adds Kotlin conveniences and bidirectional
interop.

## Layout

| Path | Holds |
| --- | --- |
| `src/main/kotlin/` | Kotlin library and wrapper |
| `src/main/java/` | Java `Answer` source reused from the Java repo, plus a Java greeter |
| `src/test/kotlin/` | Kotlin tests, including Kotlin calling Java |
| `src/test/java/` | Java test calling Kotlin |
| `pom.xml` | Maven build |
| `build.gradle.kts`, `settings.gradle.kts` | Gradle Kotlin DSL build |
| `docs/` | usage, interop, and build notes |

## Build

```bash
mvn -q test
gradle test
```

`Answer.value()` delegates to the reused Java `Answer`. `Interop.greet()` calls
the Java `JavaGreeter`, and `JavaConsumerCheck` calls Kotlin from Java. The Java
repository never depends on Kotlin.

## Rules

- Public reference only.
- Kotlin and Java sources may coexist; neither side owns the other.
- Versioned by tag.

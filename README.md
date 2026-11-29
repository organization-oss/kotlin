# kotlin

Kotlin/JVM reference package: an equivalent translation of the Java `Answer`
surface, plus a small mixed-source interop path.

## Layout

| Path | Holds |
| --- | --- |
| `src/main/kotlin/` | Kotlin library |
| `src/main/java/` | Java helper reused by Kotlin |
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

`Answer.value()` is the same value as the Java repository. `Interop.greet()`
calls the Java `JavaGreeter`, and `JavaConsumerCheck` calls Kotlin from Java.

## Rules

- Public reference only.
- Kotlin and Java sources may coexist; neither side owns the other.
- Versioned by tag.

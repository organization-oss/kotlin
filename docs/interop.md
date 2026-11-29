# Interop

The package demonstrates both directions on one JVM classpath.

## Kotlin calls Java

`src/main/kotlin/.../Interop.kt` calls `JavaGreeter.greet`.

## Java calls Kotlin

`src/test/java/.../JavaConsumerCheck.java` calls `Answer.value()` and
`InteropKt.greet`.

The Kotlin `Answer` object delegates to the copied Java `Answer` source. The Java
helper is intentionally small: reuse the Java surface where it already exists
instead of translating every line mechanically. The Java repository remains
standalone and never depends on Kotlin.

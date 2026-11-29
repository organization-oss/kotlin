# Interop

The package demonstrates both directions on one JVM classpath.

## Kotlin calls Java

`src/main/kotlin/.../Interop.kt` calls `JavaGreeter.greet`.

## Java calls Kotlin

`src/test/java/.../JavaConsumerCheck.java` calls `Answer.value()` and
`InteropKt.greet`.

The Java helper is intentionally small: reuse the Java surface where it already
exists instead of translating every line mechanically.

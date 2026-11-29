# Agent contract

- Keep the Kotlin package free of application-specific code.
- Kotlin may call the small Java helper; Java tests may call Kotlin.
- Keep task limits at 5 commits and 4 files.
- Keep Maven and Gradle builds aligned.
- Kotlin may reuse Java sources; Java must never depend on Kotlin.

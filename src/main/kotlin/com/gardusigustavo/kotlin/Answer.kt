package com.gardusigustavo.kotlin

import com.gardusigustavo.packagejava.Answer as JavaAnswer

/**
 * Kotlin surface for the Java reference implementation.
 *
 * The Java repository is standalone. This repository is the superset: it reuses
 * the Java Answer and adds Kotlin conveniences and bidirectional interop.
 */
object Answer {
    const val VALUE: Int = 42

    @JvmStatic
    fun value(): Int = JavaAnswer.value()
}

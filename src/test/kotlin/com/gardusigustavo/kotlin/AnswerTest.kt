package com.gardusigustavo.kotlin

import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Test

class AnswerTest {
    @Test
    fun answerIs42() {
        assertEquals(42, Answer.value())
    }

    @Test
    fun kotlinCallsJava() {
        assertEquals("hello, kotlin", greet("kotlin"))
    }
}

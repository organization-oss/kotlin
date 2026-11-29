package com.gardusigustavo.kotlin;

import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

class JavaConsumerCheck {
    @Test
    void javaCallsKotlin() {
        assertEquals(42, Answer.value());
        assertEquals("hello, java", InteropKt.greet("java"));
    }
}

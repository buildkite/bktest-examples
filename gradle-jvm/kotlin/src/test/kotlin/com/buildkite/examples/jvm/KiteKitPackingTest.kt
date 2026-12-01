package com.buildkite.examples.jvm

import kotlin.test.Test
import kotlin.test.assertEquals

class KiteKitPackingTest {
    @Test
    fun `lists kite kit parts alphabetically on the packing slip`() {
        assertEquals(listOf("connector", "spine"), listOf("spine", "connector").sorted())
    }
}

package com.buildkite.examples.jvm

import kotlin.math.roundToLong
import kotlin.test.Test
import kotlin.test.assertEquals

class KiteKitPartPriceTest {
    @Test
    fun `rounds a kit connector price to the nearest cent`() {
        assertEquals(125L, (1.249 * 100).roundToLong())
    }
}

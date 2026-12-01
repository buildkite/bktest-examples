package com.buildkite.examples

import org.junit.Assert.assertEquals
import org.junit.Test
import org.junit.experimental.runners.Enclosed
import org.junit.runner.RunWith

@RunWith(Enclosed::class)
class KiteParadeRouteTest {
    class WithStops {
        private val stops = listOf("launch lawn", "seafront")

        @Test
        fun reversesTheKiteParadeRouteForTheReturnWalk() {
            assertEquals(listOf("seafront", "launch lawn"), stops.reversed())
        }

        @Test
        fun showsTheRemainingParadeStopAfterLeavingTheLawn() {
            assertEquals(listOf("seafront"), stops.drop(1))
        }
    }
}

package com.buildkite.examples

import org.junit.Assert.assertEquals
import org.junit.Test
import org.junit.experimental.runners.Enclosed
import org.junit.runner.RunWith

@RunWith(Enclosed::class)
class ParcelRouteTest {
    class WithStops {
        private val stops = listOf("depot", "doorstep")

        @Test
        fun reversesParcelRouteForReturnTrip() {
            assertEquals(listOf("doorstep", "depot"), stops.reversed())
        }

        @Test
        fun keepsParcelStopsAfterLeavingDepot() {
            assertEquals(listOf("doorstep"), stops.drop(1))
        }
    }
}

package com.buildkite.examples

import org.junit.Assert.assertEquals
import org.junit.Ignore
import org.junit.Test

class KiteParadeEntryTest {
    @Test
    fun padsTheKiteParadeEntryNumberToFourDigits() {
        assertEquals("PARADE-0042", "PARADE-" + 42.toString().padStart(4, '0'))
    }

    @Test
    @Ignore("Parade organizers have not set codes for visiting teams")
    fun extractsTheVisitingTeamPrefixFromAParadeEntry() {
        assertEquals("GUEST", "GUEST-0042".substringBefore('-'))
    }
}

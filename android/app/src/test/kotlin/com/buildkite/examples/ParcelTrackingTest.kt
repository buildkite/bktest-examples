package com.buildkite.examples

import org.junit.Assert.assertEquals
import org.junit.Ignore
import org.junit.Test

class ParcelTrackingTest {
    @Test
    fun formatsParcelTrackingCode() {
        assertEquals("PARCEL-0042", "PARCEL-" + 42.toString().padStart(4, '0'))
    }

    @Test
    @Ignore("International parcel tracking is not implemented")
    fun extractsInternationalParcelPrefix() {
        assertEquals("INTL", "INTL-0042".substringBefore('-'))
    }
}

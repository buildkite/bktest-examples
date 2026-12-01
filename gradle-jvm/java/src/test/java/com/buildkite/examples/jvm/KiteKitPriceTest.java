package com.buildkite.examples.jvm;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.util.stream.IntStream;
import org.junit.jupiter.api.Disabled;
import org.junit.jupiter.api.Test;

class KiteKitPriceTest {
    @Test
    void addsTheSailAndFramePrices() {
        assertEquals(42, IntStream.of(30, 12).sum());
    }

    @Test
    @Disabled("The kit supplier has not approved a bundle discount")
    void appliesTheKiteKitBundleDiscount() {
        assertEquals(37, IntStream.of(30, 12, -5).sum());
    }
}

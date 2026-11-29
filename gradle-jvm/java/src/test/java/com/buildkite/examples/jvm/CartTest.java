package com.buildkite.examples.jvm;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Nested;
import org.junit.jupiter.api.Test;

class CartTest {
    private final List<String> cart = new ArrayList<>();

    @Test
    void keepsItemsInOrder() {
        cart.add("kite");
        cart.add("string");
        assertEquals(List.of("kite", "string"), cart);
    }

    @Test
    void recordsOneCartItem() {
        cart.add("kite");
        assertEquals(1, cart.size());
    }

    @Nested
    class WhenNew {
        @Test
        void startsWithAnEmptyCart() {
            assertTrue(cart.isEmpty());
        }
    }
}

package com.buildkite.examples.jvm;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Nested;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;

class KiteKitChecklistTest {
    private final List<String> checklist = new ArrayList<>();

    @Test
    void keepsKitPartsInPackingOrder() {
        checklist.add("sail");
        checklist.add("spine");
        assertEquals(List.of("sail", "spine"), checklist);
    }

    @ParameterizedTest
    @ValueSource(strings = {"sail", "spine"})
    void includesTheAddedKitPart(String part) {
        checklist.add(part);
        assertTrue(checklist.contains(part));
    }

    @Nested
    class BeforePacking {
        @Test
        void listsNoPackedParts() {
            assertTrue(checklist.isEmpty());
        }
    }
}

package demo;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;

class DiscountPolicyBoundaryTest {
    @Test
    void atThreshold() {
        assertEquals(10, new DiscountPolicy().discountPercent(1_000));
    }
}

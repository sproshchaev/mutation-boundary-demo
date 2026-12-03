package demo;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;

class DiscountPolicyTest {
    private final DiscountPolicy policy = new DiscountPolicy();

    @Test
    void belowThreshold() {
        assertEquals(0, policy.discountPercent(999));
    }

    @Test
    void aboveThreshold() {
        assertEquals(10, policy.discountPercent(1_001));
    }
}

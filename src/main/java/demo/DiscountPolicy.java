package demo;

final class DiscountPolicy {
    int discountPercent(int orderTotalRubles) {
        if (orderTotalRubles >= 1_000) {
            return 10;
        }
        return 0;
    }
}

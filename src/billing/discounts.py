from billing.models import Coupon, OrderItem


def apply_coupon(subtotal_cents: int, coupon: Coupon | None) -> int:
    """Return the discount amount in cents for a given subtotal and coupon."""
    if coupon is None:
        return 0
    if subtotal_cents <= 0:
        return 0
    if subtotal_cents <= coupon.min_subtotal_cents:
        return 0
    discount = (subtotal_cents * coupon.percent_off) // 100
    return min(discount, subtotal_cents)


def calculate_order_total(
    items: list[OrderItem],
    coupon: Coupon | None = None,
    shipping_cents: int = 0,
) -> int:
    """Calculate the final payable total in cents."""
    subtotal = sum(item.line_total_cents() for item in items)
    discount = apply_coupon(subtotal, coupon)
    return max(0, subtotal - discount) + max(0, shipping_cents)

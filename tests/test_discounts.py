from billing.discounts import apply_coupon, calculate_order_total
from billing.models import Coupon, OrderItem


def test_apply_coupon_above_minimum():
    coupon = Coupon(code="SAVE10", percent_off=10, min_subtotal_cents=5000)
    assert apply_coupon(6000, coupon) == 600


def test_apply_coupon_below_minimum():
    coupon = Coupon(code="SAVE10", percent_off=10, min_subtotal_cents=5000)
    assert apply_coupon(4999, coupon) == 0


def test_apply_coupon_exact_minimum():
    coupon = Coupon(code="SAVE10", percent_off=10, min_subtotal_cents=5000)
    assert apply_coupon(5000, coupon) == 500


def test_apply_coupon_none():
    assert apply_coupon(5000, None) == 0


def test_calculate_order_total_with_shipping():
    items = [OrderItem(sku="BOOK-1", unit_price_cents=3000, quantity=2)]
    coupon = Coupon(code="SAVE20", percent_off=20, min_subtotal_cents=5000)
    assert calculate_order_total(items, coupon=coupon, shipping_cents=500) == 5300
    
def test_apply_coupon_zero_subtotal():
    coupon = Coupon(code="SAVE10", percent_off=10, min_subtotal_cents=0)
    assert apply_coupon(0, coupon) == 0


def test_apply_coupon_capped_at_subtotal():
    coupon = Coupon(code="HUGE", percent_off=150, min_subtotal_cents=100)
    assert apply_coupon(500, coupon) == 500

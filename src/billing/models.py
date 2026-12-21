from dataclasses import dataclass


@dataclass(frozen=True)
class OrderItem:
    sku: str
    unit_price_cents: int
    quantity: int

    def line_total_cents(self) -> int:
        return self.unit_price_cents * self.quantity


@dataclass(frozen=True)
class Coupon:
    code: str
    percent_off: int
    min_subtotal_cents: int = 0

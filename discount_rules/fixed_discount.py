from .base import DiscountRule
from models.order import Order


class FixedDiscountRule(DiscountRule):

    def __init__(self, amount: float, min_amount: float = 0):
        self.amount = amount
        self.min_amount = min_amount

    def get_discount_amount(self, order: Order) -> float:
        if order.subtotal >= self.min_amount:
            return min(self.amount, order.subtotal)
        return 0.0

    def get_description(self) -> str:
        return f"Фиксированная скидка {self.amount} при заказе от {self.min_amount}"

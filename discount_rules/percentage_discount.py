from .base import DiscountRule
from models.order import Order


class PercentageDiscountRule(DiscountRule):

    def __init__(self, percentage: float, min_amount: float = 0):
        self.percentage = percentage
        self.min_amount = min_amount

    def get_discount_amount(self, order: Order) -> float:
        if order.subtotal >= self.min_amount:
            return order.subtotal * (self.percentage / 100)
        return 0.0

    def get_description(self) -> str:
        return f"{self.percentage}% скидка при заказе от {self.min_amount}"

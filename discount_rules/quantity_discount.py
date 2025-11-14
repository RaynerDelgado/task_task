from .base import DiscountRule
from models.order import Order


class QuantityDiscountRule(DiscountRule):

    def __init__(self, percentage: float, min_quantity: int = 0):
        self.percentage = percentage
        self.min_quantity = min_quantity

    def get_discount_amount(self, order: Order) -> float:
        total_quantity = sum(item.quantity for item in order.items)
        if total_quantity >= self.min_quantity:
            return order.subtotal * (self.percentage / 100)
        return 0.0

    def get_description(self) -> str:
        return f"{self.percentage}% скидка при покупке {self.min_quantity}+ товаров"

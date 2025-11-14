from .base import DiscountRule
from models.order import Order


class CategoryDiscountRule(DiscountRule):

    def __init__(self, percentage: float, category: str):
        self.percentage = percentage
        self.category = category

    def get_discount_amount(self, order: Order) -> float:
        category_items_total = sum(item.quantity * item.price
                                   for item in order.items
                                   if item.category == self.category)
        return category_items_total * (self.percentage / 100)

    def get_description(self) -> str:
        return f"{self.percentage}% скидка на категорию '{self.category}'"

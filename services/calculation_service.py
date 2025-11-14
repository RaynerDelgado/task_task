import concurrent.futures
from typing import List
from models.order import Order
from discount_rules.base import DiscountRule


class CalculationService:

    def __init__(self):
        self._discount_rules: List[DiscountRule] = []

    def add_discount_rule(self, rule: DiscountRule):
        self._discount_rules.append(rule)

    def clear_discount_rules(self):
        self._discount_rules.clear()

    def calculate_order_total(self, order: Order) -> Order:
        # Рассчитываем субтотал
        order.subtotal = sum(item.quantity * item.price
                             for item in order.items)

        # Применяем скидки
        total_discount = 0.0
        applied_discounts = []

        for rule in sorted(self._discount_rules,
                           key=lambda x: getattr(x, 'priority', 0)):
            discount = rule.get_discount_amount(order)
            if discount > 0:
                total_discount += discount
                applied_discounts.append(rule.get_description())

        order.discount_amount = total_discount
        order.total = max(0, order.subtotal - total_discount)
        order.applied_discounts = applied_discounts
        order.status = "calculated"

        return order

    def calculate_multiple_orders(self, orders: List[Order]) -> List[Order]:
        with concurrent.futures.ThreadPoolExecutor() as executor:
            results = list(executor.map(self.calculate_order_total, orders))
        return results

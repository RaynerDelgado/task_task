from typing import List, Optional
from models.order import Order, OrderItem
from storage.repositories.order_repository import OrderRepository
from services.calculation_service import CalculationService


class OrderService:

    def __init__(self, calculation_service: CalculationService):
        self._repository = OrderRepository()
        self._calculation_service = calculation_service

    def create_order(self, order_data) -> Order:
        # Создаем OrderItem объекты с автоматической генерацией ID
        order_items = []
        for item_data in order_data.items:
            order_item = OrderItem(**item_data.dict())
            order_items.append(order_item)

        # Создаем Order с автоматической генерацией ID
        order = Order(user_id=order_data.user_id, items=order_items)

        # Рассчитываем итоговую стоимость
        order = self._calculation_service.calculate_order_total(order)

        return self._repository.create(order)

    def get_order(self, order_id: str) -> Optional[Order]:
        return self._repository.get_by_id(order_id)

    def get_all_orders(self) -> List[Order]:
        return self._repository.get_all()

    def calculate_multiple_orders(self, orders_data: List) -> List[Order]:
        orders = []
        for order_data in orders_data:
            # Создаем OrderItem объекты
            order_items = []
            for item_data in order_data.items:
                order_item = OrderItem(**item_data.dict())
                order_items.append(order_item)

            # Создаем Order
            order = Order(user_id=order_data.user_id, items=order_items)
            orders.append(order)

        calculated_orders = self._calculation_service.calculate_multiple_orders(
            orders)

        # Сохраняем заказы
        for order in calculated_orders:
            self._repository.create(order)

        return calculated_orders

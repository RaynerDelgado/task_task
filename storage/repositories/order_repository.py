from typing import List, Optional
from storage.memory_storage import MemoryStorage
from models.order import Order


class OrderRepository:

    def __init__(self):
        self._storage = MemoryStorage[Order]()

    def get_all(self) -> List[Order]:
        return self._storage.get_all()

    def get_by_id(self, order_id: str) -> Optional[Order]:
        return self._storage.get_by_id(order_id)

    def create(self, order: Order) -> Order:
        return self._storage.create(order)

    def update(self, order: Order) -> Optional[Order]:
        return self._storage.update(order.id, order)

    def delete(self, order_id: str) -> bool:
        return self._storage.delete(order_id)

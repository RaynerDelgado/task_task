from typing import List, Optional
from storage.memory_storage import MemoryStorage
from models.discount import DiscountRule


class DiscountRepository:

    def __init__(self):
        self._storage = MemoryStorage[DiscountRule]()

    def get_all(self) -> List[DiscountRule]:
        return self._storage.get_all()

    def get_by_id(self, discount_id: str) -> Optional[DiscountRule]:
        return self._storage.get_by_id(discount_id)

    def get_by_type(self, rule_type: str) -> List[DiscountRule]:
        return [
            discount for discount in self._storage.get_all()
            if discount.rule_type == rule_type
        ]

    def create(self, discount: DiscountRule) -> DiscountRule:
        return self._storage.create(discount)

    def update(self, discount: DiscountRule) -> Optional[DiscountRule]:
        return self._storage.update(discount.id, discount)

    def delete(self, discount_id: str) -> bool:
        return self._storage.delete(discount_id)

    def clear_all(self):
        self._storage.clear()

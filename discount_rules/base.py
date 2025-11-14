from abc import ABC, abstractmethod
from models.order import Order


class DiscountRule(ABC):

    @abstractmethod
    def get_discount_amount(self, order: Order) -> float:
        pass

    @abstractmethod
    def get_description(self) -> str:
        pass

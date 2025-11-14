from typing import List, Optional
from .base import BaseEntity


class OrderItem(BaseEntity):
    product_id: str
    product_name: str
    quantity: int
    price: float
    category: Optional[str] = None


class Order(BaseEntity):
    user_id: str
    items: List[OrderItem]
    subtotal: float = 0.0
    discount_amount: float = 0.0
    total: float = 0.0
    status: str = "pending"
    applied_discounts: List[str] = []

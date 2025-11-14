from typing import List, Optional
from pydantic import BaseModel


class OrderItemCreate(BaseModel):
    product_id: str
    product_name: str
    quantity: int
    price: float
    category: Optional[str] = None


class OrderItemResponse(BaseModel):
    product_id: str
    product_name: str
    quantity: int
    price: float
    category: Optional[str] = None

    class Config:
        from_attributes = True


class OrderCreate(BaseModel):
    user_id: str
    items: List[OrderItemCreate]


class OrderResponse(BaseModel):
    id: str
    user_id: str
    items: List[OrderItemResponse]
    subtotal: float
    discount_amount: float
    total: float
    status: str
    applied_discounts: List[str]

    class Config:
        from_attributes = True

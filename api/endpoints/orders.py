from fastapi import APIRouter, HTTPException
from typing import List
from schemas.order import OrderCreate, OrderResponse
from services.order_service import OrderService
from services.calculation_service import CalculationService
from discount_rules.percentage_discount import PercentageDiscountRule
from discount_rules.fixed_discount import FixedDiscountRule

router = APIRouter()

# Инициализация сервисов с правилами скидок (глобальные экземпляры)
calculation_service = CalculationService()
calculation_service.add_discount_rule(
    PercentageDiscountRule(10, min_amount=1000))
calculation_service.add_discount_rule(FixedDiscountRule(100, min_amount=500))

order_service = OrderService(calculation_service)


@router.post("/orders/", response_model=OrderResponse)
async def create_order(order: OrderCreate):
    return order_service.create_order(order)


@router.get("/orders/{order_id}", response_model=OrderResponse)
async def get_order(order_id: str):
    order = order_service.get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@router.get("/orders/", response_model=List[OrderResponse])
async def get_all_orders():
    return order_service.get_all_orders()


@router.post("/orders/batch/", response_model=List[OrderResponse])
async def create_multiple_orders(orders: List[OrderCreate]):
    return order_service.calculate_multiple_orders(orders)

from fastapi import APIRouter, HTTPException
from typing import List
from storage.repositories.discount_repository import DiscountRepository
from schemas.discount import DiscountRuleResponse

router = APIRouter()
discount_repository = DiscountRepository()  # Глобальный экземпляр


@router.get("/discounts/", response_model=List[DiscountRuleResponse])
async def get_all_discounts():
    return discount_repository.get_all()


@router.get("/discounts/{discount_id}", response_model=DiscountRuleResponse)
async def get_discount(discount_id: str):
    discount = discount_repository.get_by_id(discount_id)
    if not discount:
        raise HTTPException(status_code=404, detail="Discount rule not found")
    return discount


@router.delete("/discounts/{discount_id}")
async def delete_discount(discount_id: str):
    success = discount_repository.delete(discount_id)
    if not success:
        raise HTTPException(status_code=404, detail="Discount rule not found")
    return {"message": "Discount rule deleted successfully"}

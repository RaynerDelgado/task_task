from typing import Any, Dict
from pydantic import BaseModel


class DiscountRuleCreate(BaseModel):
    name: str
    rule_type: str
    priority: int = 0
    config: Dict[str, Any] = {}


class DiscountRuleResponse(BaseModel):
    id: str
    name: str
    rule_type: str
    is_active: bool
    priority: int

    class Config:
        from_attributes = True

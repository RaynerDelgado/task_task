from typing import Any, Dict
from .base import BaseEntity


class DiscountRule(BaseEntity):
    name: str
    rule_type: str
    is_active: bool = True
    priority: int = 0
    config: Dict[str, Any] = {}

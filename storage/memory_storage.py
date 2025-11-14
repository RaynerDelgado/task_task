from typing import Dict, List, Optional, TypeVar, Generic
from models.base import BaseEntity

T = TypeVar('T', bound=BaseEntity)


class MemoryStorage(Generic[T]):

    def __init__(self):
        self._data: Dict[str, T] = {}

    def get_all(self) -> List[T]:
        return list(self._data.values())

    def get_by_id(self, id: str) -> Optional[T]:
        return self._data.get(id)

    def create(self, entity: T) -> T:
        self._data[entity.id] = entity
        return entity

    def update(self, id: str, entity: T) -> Optional[T]:
        if id in self._data:
            entity.update_timestamp()
            self._data[id] = entity
            return entity
        return None

    def delete(self, id: str) -> bool:
        if id in self._data:
            del self._data[id]
            return True
        return False

    def clear(self):
        self._data.clear()

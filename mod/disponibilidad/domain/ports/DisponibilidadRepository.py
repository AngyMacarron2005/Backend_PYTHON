from abc import ABC, abstractmethod
from typing import Optional, List
from mod.asesoria.domain.entities.AsesoriaDDD import AsesoriaDDD

class AsesoriaRepository(ABC):

    @abstractmethod
    async def list(self) -> List[AsesoriaDDD]:
        ...

    @abstractmethod
    async def get_by_id(self, id: str) -> AsesoriaDDD:
        ...

    @abstractmethod
    async def save(self, profile: AsesoriaDDD) -> str:
        ...

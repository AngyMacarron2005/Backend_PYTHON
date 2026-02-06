from abc import ABC, abstractmethod
from typing import Optional, List
from mod.programador.application.dto.programmer_list_dto import ProgrammerListItemDTO
from mod.programador.domain.entities.ProgrammerProfileDDD import ProgrammerProfileDDD

class ProgrammerRepository(ABC):

    @abstractmethod
    async def list(self) -> List[ProgrammerListItemDTO]:
        ...

    # @abstractmethod
    # async def get_by_id(self, programmer_id: str) -> Optional[ProgrammerProfile]:
    #     ...

    @abstractmethod
    async def get_by_id(self, id: str) -> ProgrammerProfileDDD:
        ...

    @abstractmethod
    async def create(self, profile: ProgrammerProfileDDD) -> str:
        ...

    # @abstractmethod
    # async def update(self, profile: ProgrammerProfile) -> str:
    #     ...
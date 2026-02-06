from abc import ABC, abstractmethod
from typing import Optional, List
from mod.programador.application.dto.programmer_list_dto import ProgrammerListItemDTO
from mod.programador.domain.entities.ProgrammerProfileDDD import ProgrammerProfileDDD

class ProgrammerRepository(ABC):

    @abstractmethod
    def list(self) -> List[ProgrammerProfileDDD]:
        ...

    @abstractmethod
    def getByUserId(self, id: str) -> ProgrammerProfileDDD:
        ...
    @abstractmethod
    def get_by_id(self, id: str) -> ProgrammerProfileDDD:
        ...

    @abstractmethod
    def save(self, input: ProgrammerProfileDDD) -> str:
        ...

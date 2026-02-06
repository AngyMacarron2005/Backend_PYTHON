from abc import ABC, abstractmethod
from typing import  List
from mod.portafolio.domain.entities.PortafolioDDD import PortafolioDDD

class PortafolioRepositorio(ABC):

    @abstractmethod
    def list(self) ->List[PortafolioDDD]:
        ...

    @abstractmethod
    def get_by_id(self, id: str) -> PortafolioDDD:
        ...
    @abstractmethod
    def getByProgrammerId(self, id: str) -> PortafolioDDD:
        ...

    @abstractmethod
    def save(self, input: PortafolioDDD) -> str:
        ...

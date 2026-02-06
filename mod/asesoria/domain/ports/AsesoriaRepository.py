from abc import ABC, abstractmethod
from typing import  List

from mod.asesoria.domain.entities.AsesoriaDDD import AsesoriaDDD

class AsesoriaRepository(ABC):

    @abstractmethod
    def list(self) -> List[AsesoriaDDD]:
        ...
    @abstractmethod
    def listSended(self,id:str) -> List[AsesoriaDDD]:
        ...
        
    @abstractmethod
    def listReceived(self,id:str) -> List[AsesoriaDDD]:
        ...

    @abstractmethod
    def get_by_id(self, id: str) -> AsesoriaDDD:
        ...

    @abstractmethod
    def save(self, input: AsesoriaDDD) -> str:
        ...


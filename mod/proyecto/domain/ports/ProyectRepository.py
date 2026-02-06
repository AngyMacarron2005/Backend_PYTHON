from abc import ABC, abstractmethod
from mod.proyecto.domain.entities.ProyectoDDD import ProyectoDDD
from typing import List

class ProyectRepository(ABC):

    @abstractmethod
    def list(self) -> List[ProyectoDDD]:
        ...
        
    @abstractmethod
    def getByPortafolioId(self,id:str) -> List[ProyectoDDD]:
        ...


    @abstractmethod
    def get_by_id(self, id: str) -> ProyectoDDD:
        ...

    @abstractmethod
    def save(self, input: ProyectoDDD) -> str:
        ...

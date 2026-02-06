from abc import ABC, abstractmethod
from types import CoroutineType
from typing import Optional, List
from mod.usuario.domain.entities.UsuarioDDD import UsuarioDDD

class UserRepository(ABC):

    @abstractmethod
    def list(self) ->List[UsuarioDDD]:
        ...

    @abstractmethod
    def get_by_id(self, id: str) -> UsuarioDDD|None:
        ...
    @abstractmethod
    def getByFirebaseId(self, id: str) -> UsuarioDDD|None:
        ...

    @abstractmethod
    def save(self, input: UsuarioDDD) -> str:
        ...

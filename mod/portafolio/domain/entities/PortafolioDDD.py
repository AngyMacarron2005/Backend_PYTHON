
from typing import List, Optional
from mod.proyecto.domain.entities.ProyectoDDD import ProyectoDDD


class PortafolioDDD:
    def __init__(
        self,
        owner_id: str,
        title: str,
        description: Optional[str] = None,
        id: Optional[str] = None,
    ):
        self._id: Optional[str] = id
        self._owner_id: str = owner_id
        self._title: str = title
        self._description: Optional[str] = description

        self._projects: List[ProyectoDDD] = []

    # ===== Setters =====
    def set_title(self, title: str) -> None:
        self._title = title

    def set_description(self, description: str) -> None:
        self._description = description

    # ===== Getters =====
    def get_id(self) -> str:
        return self._id

    def get_owner_id(self) -> str:
        return self._owner_id

    def get_title(self) -> str:
        return self._title

    def get_description(self) -> Optional[str]:
        return self._description

    # ===== Projects =====
    def add_project(self, proyecto: ProyectoDDD) -> None:
        self._projects.append(proyecto)

    def get_projects(self) -> List[ProyectoDDD]:
        return self._projects

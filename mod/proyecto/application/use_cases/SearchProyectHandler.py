from __future__ import annotations

from mod.proyecto.domain.ports.ProyectRepository import ProyectRepository
from mod.proyecto.application.dto.ProyectOutputDTO import ProyectOutputDTO


class SearchProyectHandler:
    def __init__(self, repo: ProyectRepository):
        self.repo = repo

    def execute(self, id: str) -> ProyectOutputDTO:
        p = self.repo.get_by_id(id)
        return ProyectOutputDTO(
            description=p.get_description(),
            id=p.get_id(),
            liveDemoUrl=p.get_url_deploy(),
            participation=p.get_participation_type(),
            portafolioId=p.get_portafolio_id(),
            repositoryUrl=p.get_url_repo(),
            section=p.get_section(),
            title=p.get_title(),
        )

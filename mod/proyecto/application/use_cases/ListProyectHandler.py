from __future__ import annotations
from typing import List

from mod.proyecto.domain.ports.ProyectRepository import ProyectRepository
from mod.proyecto.application.dto.ProyectOutputDTO import ProyectOutputDTO


class ListProyectHandler:
    def __init__(self, repo: ProyectRepository):
        self.repo = repo

    def execute(self) -> List[ProyectOutputDTO]:
        rows = self.repo.list()
        return [
            ProyectOutputDTO(
                description=p.get_description(),
                id=p.get_id(),
                liveDemoUrl=p.get_url_deploy(),
                participation=p.get_participation_type(),
                portafolioId=p.get_portafolio_id(),
                repositoryUrl=p.get_url_repo(),
                section=p.get_section(),
                title=p.get_title(),
            )
            for p in rows
        ]

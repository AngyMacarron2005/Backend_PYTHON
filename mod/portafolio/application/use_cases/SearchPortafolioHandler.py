from __future__ import annotations

from mod.portafolio.domain.ports.PortafolioRepositorio import PortafolioRepositorio
from mod.portafolio.application.dto.PortafolioOutputDTO import PortafolioOutputDTO
from mod.proyecto.application.dto.ProyectOutputDTO import ProyectOutputDTO
from mod.proyecto.domain.ports.ProyectRepository import ProyectRepository


class SearchPortafolioHandler:
    def __init__(self, repo: PortafolioRepositorio, projectRepo: ProyectRepository):
        self.repo = repo
        self.projectRepo = projectRepo

    def execute(self, id: str) -> ProyectOutputDTO:
        p = self.repo.get_by_id(id)
        print(p)
        proyects = self.projectRepo.getByPortafolioId(id)
        return PortafolioOutputDTO(
            title=p.get_title(),
            description=p.get_description(),
            id=p.get_id(),
            ownerId=p.get_owner_id(),
            project=[
                ProyectOutputDTO(
                    description=d.get_description(),
                    id=d.get_id(),
                    liveDemoUrl=d.get_url_deploy(),
                    participation=d.get_participation_type(),
                    portafolioId=d.get_portafolio_id(),
                    repositoryUrl=d.get_url_repo(),
                    section=d.get_section(),
                    title=d.get_title(),
                ).__dict__
                for d in proyects
            ],
        )

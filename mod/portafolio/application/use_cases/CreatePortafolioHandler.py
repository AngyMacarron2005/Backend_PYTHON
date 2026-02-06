from __future__ import annotations

from mod.portafolio.domain.ports.PortafolioRepositorio import PortafolioRepositorio
from mod.portafolio.domain.entities.PortafolioDDD import PortafolioDDD
from mod.portafolio.application.dto.PortafolioCreateDTO import PortafolioCreateDTO


class CreatePortafolioHandler:
    def __init__(self, repo: PortafolioRepositorio):
        self.repo = repo

    def execute(self, input: PortafolioCreateDTO) -> str:
        user = PortafolioDDD(
            description=input.description,
            id="Se borra",
            owner_id=input.programmerProfileId,
            title=input.title,
        )
        resp = self.repo.save(user)
        return resp

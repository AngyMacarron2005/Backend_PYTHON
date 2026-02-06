from __future__ import annotations
from typing import List

from mod.portafolio.domain.ports.PortafolioRepositorio import PortafolioRepositorio
from mod.portafolio.application.dto.PortafolioOutputDTO import PortafolioOutputDTO



class ListPortafolioHandler:
    def __init__(self, repo: PortafolioRepositorio):
        self.repo = repo

    def execute(self) -> List[PortafolioOutputDTO]:
        rows = self.repo.list()
        
        return [
            PortafolioOutputDTO(
                title=p.get_title(),
                description=p.get_description(),
                id=p.get_id(),
                ownerId=p.get_owner_id(),
                project=[],
            )
            for p in rows
        ]

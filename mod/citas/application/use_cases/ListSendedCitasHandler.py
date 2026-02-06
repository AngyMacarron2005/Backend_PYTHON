from __future__ import annotations
from typing import List

from mod.asesoria.domain.ports.AsesoriaRepository import AsesoriaRepository
from mod.usuario.domain.ports.UserRepository import UserRepository
from mod.portafolio.domain.ports.PortafolioRepositorio import PortafolioRepositorio
from mod.asesoria.application.dto.AsesoriaOutputDTO import AsesoriaOutputDTO


class ListSendedCitasHandler:
    def __init__(self, repo: AsesoriaRepository,userRepo: UserRepository):
        self.repo = repo
        self.userRepo = userRepo

    def execute(self,id:str) -> List[AsesoriaOutputDTO]:
        user = self.userRepo.getByFirebaseId(id)
        rows = self.repo.listSended(user.get_id())
        return [
            AsesoriaOutputDTO(
                comment=p.get_comment(),
                date=p.get_date(),
                durationMin=p.get_duration_min(),
                hour=p.get_hour(),
                programmerId=p.get_programmer_id(),
                responseMessage=p.get_response_message(),
                status=p.get_status(),
            )
            for p in rows
        ]

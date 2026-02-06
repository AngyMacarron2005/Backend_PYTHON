from __future__ import annotations
from typing import List

from mod.asesoria.domain.ports.AsesoriaRepository import AsesoriaRepository
from mod.usuario.domain.ports.UserRepository import UserRepository
from mod.portafolio.domain.ports.PortafolioRepositorio import PortafolioRepositorio
from mod.asesoria.application.dto.AsesoriaOutputDTO import AsesoriaOutputDTO


class ListReceivedCitasHandler:
    def __init__(self, repo: AsesoriaRepository,userRepo: UserRepository, portafolioRepo: PortafolioRepositorio):
        self.repo = repo
        self.userRepo = userRepo
        self.portafolioRepo = portafolioRepo

    def execute(self,id:str) -> List[AsesoriaOutputDTO]:
        user = self.userRepo.getByFirebaseId(id)
        if user is None:
            raise Exception("Usuario no encontrado")
        if user.get_role() != "PROGRAMMER":
            raise Exception("El usuario no es un programador")
        portafolio = self.portafolioRepo.getByProgrammerId(user.get_programmer_profile()._id)
        if portafolio is None:
            raise Exception("El programador no tiene un portafolio")
        rows = self.repo.listReceived(portafolio.get_id())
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

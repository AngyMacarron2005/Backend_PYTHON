from __future__ import annotations
from typing import List

from mod.usuario.domain.ports.UserRepository import UserRepository
from mod.portafolio.domain.ports.PortafolioRepositorio import PortafolioRepositorio
from mod.proyecto.domain.ports.ProyectRepository import ProyectRepository
from mod.proyecto.domain.entities.ProyectoDDD import ProyectoDDD
from mod.proyecto.application.dto.ProyectCreateDTO import ProyectCreateDTO
from shared.app_error import AppError


class CreateProyectHandler:
    def __init__(
        self,
        repo: ProyectRepository,
        userRepo: UserRepository,
        portafolioRepo: PortafolioRepositorio,
    ):
        self.repo = repo
        self.userRepo = userRepo
        self.portafolioRepo = portafolioRepo

    def execute(self, input: ProyectCreateDTO) -> str:
        user = self.userRepo.getByFirebaseId(input.userId)
        portafolio = self.portafolioRepo.getByProgrammerId(
            user.get_programmer_profile()._id
        )
        if not portafolio:
            raise AppError.not_found("El usuario no tiene un portafolio asociado")
        proyect = ProyectoDDD(
            description=input.description,
            id="Se borra",
            live_demo_url=input.liveDemoUrl,
            participation=input.participation,
            portafolio_id=portafolio.get_id(),
            repository_url=input.repositoryUrl,
            section=input.section,
            title=input.title,
        )
        resp = self.repo.save(proyect)
        return resp

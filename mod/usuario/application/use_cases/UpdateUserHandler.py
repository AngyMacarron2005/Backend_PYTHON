from __future__ import annotations
from typing import List

from mod.usuario.domain.ports.UserRepository import UserRepository
from mod.programador.domain.entities.ProgrammerProfileDDD import ProgrammerProfileDDD
from mod.portafolio.domain.entities.PortafolioDDD import PortafolioDDD
from mod.usuario.application.dto.UserUpdateDTO import UserUpdateDTO
from mod.programador.domain.ports.ProgrammerRepository import ProgrammerRepository
from mod.portafolio.domain.ports.PortafolioRepositorio import PortafolioRepositorio


class UpdateUserHandler:
    def __init__(
        self,
        repo: UserRepository,
        programmerRepo: ProgrammerRepository,
        portafolioRepo: PortafolioRepositorio,
    ):
        self.repo = repo
        self.programmerRepo = programmerRepo
        self.portafolioRepo = portafolioRepo

    def execute(self, input: UserUpdateDTO, userId: str) -> str:
        prev = self.repo.get_by_id(userId)
        prev.set_username(input.displayName)
        if prev.get_role() != input.role:
            prev.set_rol(input.role)
        resp = self.repo.save(prev)
        if input.role == "PROGRAMMER":
            try:
                self.programmerRepo.getByUserId(id)
                print("Perfil de programador ya existe")
            except:
                profile = ProgrammerProfileDDD(
                    id="",
                    user_id=userId,
                    name=prev.get_username(),
                    specialty="Ninguna",
                    bio="Ninguna por ahora",
                    avatar_url=None,
                    contact_links=[],
                    availability=[],
                )
                createdProfileId = self.programmerRepo.save(profile)
                portaf = PortafolioDDD(
                    createdProfileId,
                    "Nuevo portafolio",
                    "Este es un portafolio por defecto",
                    "Se elimina luego",
                )
                self.portafolioRepo.save(portaf)

        return resp

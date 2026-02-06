from __future__ import annotations
from typing import List

from mod.programador.domain.ports.ProgrammerRepository import ProgrammerRepository
from mod.programador.domain.entities.AvailabilityDDD import AvailabilityDDD
from mod.programador.application.dto.programmer_update_dto import ProgrammerProfileUpdateDTO
from mod.usuario.infra.repo.UserCommandDB import UserCommandDB


class UpdateProgrammerHandler:
    def __init__(self, repo: ProgrammerRepository, userRepo: UserCommandDB):
        self.repo = repo
        self.userRepo = userRepo

    def execute(self, input: ProgrammerProfileUpdateDTO) -> str:
        user = self.userRepo.getByFirebaseId(input.userId)
        if not user:
            raise Exception("Usuario no encontrado")
        profile = self.repo.getByUserId(user.get_id())
        if not profile:
            raise Exception("Programador no encontrado")
        profile._bio = input.bio
        profile._specialty=input.specialty
        for disp in input.disponibilidad:
            profile._availability.append(AvailabilityDDD(disp.startMinutes,disp.endMinutes,disp.day))
        self.repo.save(profile)

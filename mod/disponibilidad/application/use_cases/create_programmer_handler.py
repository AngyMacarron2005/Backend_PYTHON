from __future__ import annotations
from typing import List

from mod.programador.domain.ports.ProgrammerRepository import ProgrammerRepository
from mod.programador.domain.entities.ProgrammerProfileDDD import ProgrammerProfileDDD
from mod.programador.application.dto.programmer_create_dto import (
    ProgrammerProfileCreateDTO,
)


class CreateProgrammerUseCase:
    def __init__(self, repo: ProgrammerRepository):
        self.repo = repo

    def execute(self, input: ProgrammerProfileCreateDTO) -> str:
        progr = ProgrammerProfileDDD(
            "dummy_id",
            input.userId,
            "Sin definoir",
            input.specialty,
            input.bio,
            None,
            [],
        )
        self.repo.create(progr)

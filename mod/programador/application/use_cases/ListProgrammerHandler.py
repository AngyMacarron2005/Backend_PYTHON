from __future__ import annotations
from typing import List

from mod.programador.domain.ports.ProgrammerRepository import ProgrammerRepository
from mod.programador.application.dto.programmer_list_dto import (
    ProgrammerListItemDTO,
    DisponibilidadItem,
)


class ListProgrammerHandler:
    def __init__(self, repo: ProgrammerRepository):
        self.repo = repo

    def execute(self) -> List[ProgrammerListItemDTO]:
        rows = self.repo.list()
        return [
            ProgrammerListItemDTO(
                avatarUrl=p._avatar_url,
                bio=p._bio,
                disponibilidad=[
                    DisponibilidadItem(
                        day=a.day,
                        startMinutes=a.start_minutes,
                        endMinutes=a.end_minutes,
                    ).__dict__
                    for a in (p._availability or [])
                ],
                id=p._id,
                name=p._name,
                portafolioId=p._portafolioId,
                specialty=p._specialty,
                userId=p._user_id,
            )
            for p in rows
        ]

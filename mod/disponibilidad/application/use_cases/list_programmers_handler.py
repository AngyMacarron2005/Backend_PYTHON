from __future__ import annotations
from typing import List

from mod.programador.domain.ports.ProgrammerRepository import ProgrammerRepository
from mod.programador.application.dto.programmer_list_dto import ProgrammerListItemDTO


class ListProgrammersUseCase:
    def __init__(self, repo: ProgrammerRepository):
        self.repo = repo

    def execute(self) -> List[ProgrammerListItemDTO]:
        rows = self.repo.list()
        return [
            ProgrammerListItemDTO(
                id=p.id,
                name=p.name,
                specialty=p.specialty,
                avatar_url=p.avatar_url,
                bio=p.bio,
                user_id=p.user_id,
            )
            for p in rows
        ]

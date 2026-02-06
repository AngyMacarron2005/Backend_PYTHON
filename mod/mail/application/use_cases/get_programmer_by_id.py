from __future__ import annotations

from mod.programador.domain.ports.ProgrammerRepository import ProgrammerRepository
from mod.programador.application.dto.programmer_list_dto import ProgrammerListItemDTO


class SearchProgrammerUseCase:
    def __init__(self, repo: ProgrammerRepository):
        self.repo = repo

    def execute(self, id:str) -> ProgrammerListItemDTO:
        p = self.repo.get_by_id(id)
        return ProgrammerListItemDTO(
                id=p.id,
                name=p.name,
                specialty=p.specialty,
                avatar_url=p.avatar_url,
                bio=p.bio,
                user_id=p.user_id,
            )

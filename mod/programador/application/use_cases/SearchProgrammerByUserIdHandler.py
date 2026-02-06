from __future__ import annotations

from mod.programador.domain.ports.ProgrammerRepository import ProgrammerRepository
from mod.usuario.domain.ports.UserRepository import UserRepository
from mod.programador.application.dto.programmer_list_dto import ProgrammerListItemDTO


class SearchProgrammerByUserIdHandler:
    def __init__(self, repo: ProgrammerRepository,userRepo:UserRepository):
        self.repo = repo
        self.userRepo = userRepo

    def execute(self, id:str) -> ProgrammerListItemDTO:
        user = self.userRepo.getByFirebaseId(id)
        if not user:
            raise Exception("Usuario no encontrado")
        p = self.repo.getByUserId(user.get_id())
        return ProgrammerListItemDTO(
                id=p._id,
                name=p._name,
                specialty=p._specialty,
                avatar_url=p._avatar_url,
                bio=p._bio,
                user_id=p._user_id,
                portafolioId=p._portafolioId
            )

from __future__ import annotations
from typing import List

from mod.usuario.domain.ports.UserRepository import UserRepository
from mod.usuario.application.dto.UserOutputDTO import UserOutputDTO


class ListUserHandler:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def  execute(self) -> List[UserOutputDTO]:
        rows = self.repo.list()
        return [
            UserOutputDTO(
                email=p.get_email(),
                firebaseUid=p.get_firebase_uid(),
                foto_perfil=p.get_foto_perfil(),
                id=p.get_id(),
                rol=p.get_role(),
                username=p.get_username(),
            )
            for p in rows
        ]

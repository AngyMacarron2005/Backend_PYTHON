from __future__ import annotations

from mod.usuario.domain.ports.UserRepository import UserRepository
from mod.usuario.application.dto.UserOutputDTO import UserOutputDTO


class SearchUserHandler:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def execute(self, id: str) -> UserOutputDTO:
        p = self.repo.getByFirebaseId(id)
        if p is None:
            p = self.repo.get_by_id(id)
        return UserOutputDTO(
            email=p.get_email(),
            firebaseUid=p.get_firebase_uid(),
            foto_perfil=p.get_foto_perfil(),
            id=p.get_id(),
            rol=p.get_role(),
            username=p.get_username(),
        )

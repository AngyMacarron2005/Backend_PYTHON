from __future__ import annotations

from mod.usuario.domain.ports.UserRepository import UserRepository
from mod.usuario.domain.entities.UsuarioDDD import UsuarioDDD
from mod.usuario.application.dto.UserCreateDTO import UserCreateDTO
from dataclasses import dataclass

@dataclass
class ResponseLogin:
    rol:str
    id:str
    
class CreateUserHandler:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def execute(self, input: UserCreateDTO) -> dict:
        user = self.repo.getByFirebaseId(input.firebaseUid)
        if user is not None:
            return {
                "id": user.get_id(),
                "rol": user.get_role()
            }
        
        user = UsuarioDDD(
            email=input.email,
            firebase_uid=input.firebaseUid,
            foto_perfil=input.foto_perfil,
            id="new",
            rol="USER",
            username=input.displayName,
        )
        resp = self.repo.save(user)
        return {
            "id": resp,
            "rol": user.get_role()
        }
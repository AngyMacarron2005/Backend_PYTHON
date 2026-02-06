from secrets import token_hex
from typing import Optional, List
from enum import Enum
from mod.programador.domain.entities.ProgrammerProfileDDD import ProgrammerProfileDDD


class UsuarioDDD:
    def __init__(
        self,
        firebase_uid: str,
        username: str,
        email: str,
        rol: str,
        foto_perfil: Optional[str] = None,
        id: Optional[str] = None
    ):
        self._id: str = id or token_hex(12)
        self._firebase_uid: str = firebase_uid
        self._username: str = username
        self._foto_perfil: Optional[str] = foto_perfil
        self._email: str = email
        self._rol: str = rol

        self._programmer_profile: Optional[str] = None
        self._redes_sociales: List[str] = []

    # ===== Setters =====
    def set_username(self, username: str) -> None:
        self._username = username

    def set_email(self, email: str) -> None:
        self._email = email

    def set_rol(self, rol: str|None) -> None:
        self._rol = rol

    def set_programmer_profile(self, prof: ProgrammerProfileDDD) -> None:
        self._programmer_profile = prof

    # ===== Getters =====
    def get_role(self) -> str:
        return self._rol

    def get_id(self) -> str:
        return self._id

    def get_username(self) -> str:
        return self._username

    def get_firebase_uid(self) -> str:
        return self._firebase_uid

    def get_foto_perfil(self) -> Optional[str]:
        return self._foto_perfil

    def get_email(self) -> str:
        return self._email

    def get_programmer_profile(self) -> Optional[ProgrammerProfileDDD]:
        return self._programmer_profile


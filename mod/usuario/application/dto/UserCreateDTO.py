from dataclasses import dataclass
from typing import List


@dataclass
class UserCreateDTO:
    firebaseUid: str
    email: str
    displayName: str
    foto_perfil: str

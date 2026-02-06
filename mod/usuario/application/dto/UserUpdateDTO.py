from dataclasses import dataclass

@dataclass
class UserUpdateDTO:
    displayName: str
    role: str
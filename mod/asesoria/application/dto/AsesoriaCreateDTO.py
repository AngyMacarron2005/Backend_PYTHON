from dataclasses import dataclass
from typing import List


@dataclass
class AsesoriaCreateDTO:
    date: str
    durationMin: int
    comment: str
    programmerId: str
    userId: str
    
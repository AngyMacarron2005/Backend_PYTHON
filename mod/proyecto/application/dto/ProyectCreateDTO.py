from dataclasses import dataclass
from typing import List


@dataclass
class ProyectCreateDTO:
    description: str
    liveDemoUrl: str|None
    userId: str
    repositoryUrl: str|None
    participation: str
    section: str
    title: str
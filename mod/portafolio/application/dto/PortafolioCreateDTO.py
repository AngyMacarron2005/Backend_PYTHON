from dataclasses import dataclass

@dataclass
class PortafolioCreateDTO:
    programmerProfileId: str
    description: str
    title: str
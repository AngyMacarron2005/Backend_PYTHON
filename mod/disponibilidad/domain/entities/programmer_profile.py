from dataclasses import dataclass
from typing import Optional, List
from .availability import Availability

@dataclass
class ProgrammerProfileDDD:
    id: str
    user_id: str
    name: str
    specialty: Optional[str]
    bio: Optional[str]
    avatar_url: Optional[str]
    contact_links: Optional[str]  # store as JSON string if you want
    availability: List[Availability]

    def validate(self) -> None:
        if not self.user_id.strip():
            raise ValueError("user_id is required")
        if not self.name.strip():
            raise ValueError("name is required")
        for a in self.availability:
            a.validate()
from dataclasses import dataclass
from typing import Optional, List
from .AvailabilityDDD import AvailabilityDDD

@dataclass
class ProgrammerProfileDDD:
    def __init__(
        self,
        id: str,
        user_id: str,
        name: str,
        specialty: Optional[str],
        bio: Optional[str],
        avatar_url: Optional[str],
        contact_links: Optional[str],
        availability: List[AvailabilityDDD],
        portafolioId: str,
    ):
        self._id = id
        self._user_id = user_id
        self._name = name
        self._specialty = specialty
        self._bio = bio
        self._avatar_url = avatar_url
        self._contact_links = contact_links
        self._availability = availability or []
        self._portafolioId = portafolioId
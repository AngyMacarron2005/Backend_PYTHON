from secrets import token_hex
from typing import Optional
from enum import Enum






class ProyectoDDD:
    def __init__(
        self,
        title: str,
        description: str,
        section: str,
        participation: str,
        portafolio_id: str,
        repository_url: Optional[str] = None,
        live_demo_url: Optional[str] = None,
        id: Optional[str] = None,
    ):
        self._id: str = id or token_hex(12)
        self._title: str = title
        self._description: str = description
        self._section: str = section
        self._participation: str = participation
        self._repository_url: Optional[str] = repository_url
        self._live_demo_url: Optional[str] = live_demo_url
        self._portafolio_id: str = portafolio_id

    # ===== Getters =====
    def get_id(self) -> str:
        return self._id

    def get_portafolio_id(self) -> str:
        return self._portafolio_id 

    def get_section(self) -> str:
        return self._section

    def get_title(self) -> str:
        return self._title

    def get_description(self) -> str:
        return self._description
                                                                                                                                                                                                                                                                                                            
    def get_participation_type(self) -> str:
        return self._participation

    def get_url_repo(self) -> Optional[str]:
        return self._repository_url

    def get_url_deploy(self) -> Optional[str]:
        return self._live_demo_url

from __future__ import annotations



from mod.portafolio.application.dto.PortafolioUpdateDTO import PortafolioUpdateDTO
from mod.portafolio.domain.ports.PortafolioRepositorio import PortafolioRepositorio


class UpdatePortafolioHandler:
    def __init__(self, repo: PortafolioRepositorio):
        self.repo = repo

    def execute(self, input: PortafolioUpdateDTO, portafolioId: str) -> str:
        prev = self.repo.get_by_id(portafolioId)
        prev.set_description(input.description)
        prev.set_title(input.title)

        self.repo.save(prev)

        return portafolioId
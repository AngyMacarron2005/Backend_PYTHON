from sqlalchemy.orm import Session

from src.alchemy.alchemy import Project
from mod.proyecto.domain.ports.ProyectRepository import ProyectRepository
from mod.proyecto.domain.entities.ProyectoDDD import ProyectoDDD


class ProyectCommandDB(ProyectRepository):
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, id):
        row = self.db.query(Project).filter(Project.id == id).first()

        return ProyectoDDD(
            row.title,
            row.description,
            row.section,
            row.participation,
            row.portfolio_id,
            row.repository_url,
            row.live_demo_url,
            row.id,
        )

    def list(self):
        rows = self.db.query(Project).all()
        return [
            ProyectoDDD(
                row.title,
            row.description,
            row.section,
            row.participation,
            row.portfolio_id,
            row.repository_url,
            row.live_demo_url,
            row.id,
            )
            for row in rows
        ]
    
    def getByPortafolioId(self, id):
        rows = self.db.query(Project).filter(Project.portfolio_id==id).all()
        return [
            ProyectoDDD(
                row.title,
            row.description,
            row.section,
            row.participation,
            row.portfolio_id,
            row.repository_url,
            row.live_demo_url,
            row.id,
            )
            for row in rows
        ]

    def save(self, input):
        proyect = (
            self.db.query(Project)
            .filter(Project.id == input.get_id())
            .one_or_none()
        )

        if proyect:
            proyect.description = input.get_description()
            proyect.participation = input.get_participation_type()
            proyect.title = input.get_title()
            proyect.live_demo_url = input.get_url_deploy()
            proyect.repository_url = input.get_url_repo()
            proyect.portfolio_id = input.get_portafolio_id()
            proyect.section = input.get_section()
        else:
            proyect = Project(
                description = input.get_description(),
                participation = input.get_participation_type(),
                title = input.get_title(),
                live_demo_url = input.get_url_deploy(),
                repository_url = input.get_url_repo(),
                portfolio_id = input.get_portafolio_id(),
                section = input.get_section(),
            )
            self.db.add(proyect)

        self.db.commit()
        self.db.refresh(proyect)
        return proyect.id

from sqlalchemy.orm import Session

from src.alchemy.alchemy import Portfolio
from mod.portafolio.domain.ports.PortafolioRepositorio import PortafolioRepositorio
from mod.portafolio.domain.entities.PortafolioDDD import PortafolioDDD


class PortafolioCommandDB(PortafolioRepositorio):
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, id):
        row =  self.db.query(Portfolio).filter(Portfolio.id == id).first()
        return PortafolioDDD(
            description=row.description,id=row.id,owner_id=row.id,title=row.title
        )

    def getByProgrammerId(self, id):
        row =  self.db.query(Portfolio).filter(Portfolio.owner_id == id).first()

        return PortafolioDDD(
            description=row.description,id=row.id,owner_id=row.id,title=row.title
        )

    def list(self):
        rows =   self.db.query(Portfolio).all()
        return [
            PortafolioDDD(
                description=row.description,id=row.id,owner_id=row.id,title=row.title
            )
            for row in rows
        ]

    def save(self, input):
        portafolio =  (
            self.db.query(Portfolio)
            .filter(Portfolio.id == input.get_id())
            .one_or_none()
        )

        if portafolio:
            portafolio.title = input.get_title()
            portafolio.description = input.get_description()
        else:
            portafolio = Portfolio(
                title = input.get_title(),
                description = input.get_description(),
                owner_id = input.get_owner_id()
            )
            self.db.add(portafolio)

        self.db.commit()
        self.db.refresh(portafolio)
        return portafolio.id

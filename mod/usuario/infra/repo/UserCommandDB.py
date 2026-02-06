from sqlalchemy.orm import Session

from src.alchemy.alchemy import User, Portfolio
from mod.usuario.domain.ports.UserRepository import UserRepository
from mod.usuario.domain.entities.UsuarioDDD import UsuarioDDD
from mod.programador.domain.entities.ProgrammerProfileDDD import ProgrammerProfileDDD
from shared.app_error import AppError


class UserCommandDB(UserRepository):
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, id):
        row = self.db.query(User).filter(User.id == id).first()
        if row is None:
            return None
        return UsuarioDDD(
            row.firebase_uid, row.display_name, row.email, row.role, None, row.id
        )

    def getByFirebaseId(self, id):
        row = self.db.query(User).filter(User.firebase_uid == id).first()
        if row is None:
            return None
        data = UsuarioDDD(
            row.firebase_uid, row.display_name, row.email, row.role, row.picture, row.id
        )
        if row.profile is None:
            return data

        data.set_programmer_profile(
            ProgrammerProfileDDD(
                row.profile.id,
                row.profile.user_id,
                row.profile.name,
                row.profile.specialty,
                row.profile.bio,
                None,
                None,
                [],
                row.profile.portfolio.id
            )
        )
        return data

    def list(self):
        rows = self.db.query(User).all()
        return [
            UsuarioDDD(
                row.firebase_uid, row.display_name, row.email, row.role, None, row.id
            )
            for row in rows
        ]

    def save(self, input):
        user = (
            self.db.query(User)
            .filter(User.firebase_uid == input.get_firebase_uid())
            .one_or_none()
        )

        if user:
            user.display_name = input.get_username()
            user.email = input.get_email()
            user.picture = input.get_foto_perfil()
            user.role = input.get_role()
        else:
            user = User(
                firebase_uid=input.get_firebase_uid(),
                display_name=input.get_username(),
                email=input.get_email(),
                picture=input.get_foto_perfil(),
                role=input.get_role(),
            )
            self.db.add(user)

        self.db.commit()
        self.db.refresh(user)
        return user.id

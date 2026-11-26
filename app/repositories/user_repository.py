from sqlalchemy.orm import Session

from app.database.models import users


class UserRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_email(self, email: str):
        return self.session.query(users).filter(users.email == email).first()

    def get_by_id(self, usuario_id: int):
        return self.session.query(users).filter(users.id == usuario_id).first()

    def list_all(self):
        return self.session.query(users).all()

    def add(self, usuario: users):
        self.session.add(usuario)

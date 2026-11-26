from sqlalchemy.orm import Session

from app.database.models import products


class ProductRepository:
    def __init__(self, session: Session):
        self.session = session

    def list_all(self):
        return self.session.query(products).all()

    def get_by_id(self, product_id: int):
        return self.session.query(products).filter(products.id == product_id).first()

    def get_by_name(self, nome: str):
        return self.session.query(products).filter(products.nome == nome).first()

    def add(self, produto: products):
        self.session.add(produto)

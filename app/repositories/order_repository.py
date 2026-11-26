from sqlalchemy.orm import Session

from app.database.models import orders, products, order_itens


class OrderRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_product_by_id(self, product_id: int):
        return self.session.query(products).filter(products.id == product_id).first()

    def add_order(self, pedido: orders):
        self.session.add(pedido)
        self.session.flush()

    def add_item(self, item: order_itens):
        self.session.add(item)

    def get_by_id(self, order_id: int):
        return self.session.query(orders).filter(orders.id == order_id).first()

    def list_all(self):
        return self.session.query(orders).all()

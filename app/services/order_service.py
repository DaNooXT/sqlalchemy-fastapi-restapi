from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.database.models import order_itens, orders
from app.repositories.order_repository import OrderRepository


class OrderService:
    def __init__(self, session: Session):
        self.repository = OrderRepository(session)
        self.session = session

    def create_order(self, pedido):
        total = 0
        produtos_cache = {}

        try:
            for item in pedido.itens:
                item_existente = self.repository.get_product_by_id(item.product_id)

                if not item_existente:
                    raise HTTPException(status_code=400, detail="Produdto nao existe")

                if item.quantidade > item_existente.estoque:
                    raise HTTPException(status_code=400, detail="Estoque insuficiente")

                if item.quantidade <= 0:
                    raise HTTPException(status_code=400, detail="Quantidade invalida")

                produtos_cache[item.product_id] = item_existente

            novo_pedido = orders(user_id=pedido.user_id, status="PENDENTE")
            self.repository.add_order(novo_pedido)

            for item in pedido.itens:
                item_existente = produtos_cache[item.product_id]

                subtotal = item.quantidade * item_existente.preco
                total += subtotal

                item_existente.estoque -= item.quantidade

                novo_item = order_itens(
                    order_id=novo_pedido.id,
                    product_id=item_existente.id,
                    quantidade=item.quantidade,
                    preco_unitario=item_existente.preco,
                )
                self.repository.add_item(novo_item)

            novo_pedido.total = total

            self.session.commit()
            self.session.refresh(novo_pedido)

            return novo_pedido
        except Exception:
            self.session.rollback()
            raise HTTPException(status_code=500, detail="Erro Interno")

    def get_order(self, order_id: int):
        pedido = self.repository.get_by_id(order_id)

        if not pedido:
            raise HTTPException(status_code=400, detail="Pedido Inexistente")

        return pedido

    def list_orders(self):
        return self.repository.list_all()

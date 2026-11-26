from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.database.models import products
from app.repositories.product_repository import ProductRepository


class ProductService:
    def __init__(self, session: Session):
        self.repository = ProductRepository(session)
        self.session = session

    def list_products(self):
        return self.repository.list_all()

    def edit_product(self, product_id: int, produto):
        produto_existente = self.repository.get_by_id(product_id)

        if not produto_existente:
            raise HTTPException(status_code=404, detail="Produto nao encontrado")

        dados = produto.model_dump()

        for chave, valor in dados.items():
            setattr(produto_existente, chave, valor)

        self.session.commit()
        self.session.refresh(produto_existente)

        return produto_existente

    def create_product(self, produto):
        produto_existente = self.repository.get_by_name(produto.nome)

        if produto_existente:
            raise HTTPException(status_code=400, detail="produto ja existente")

        try:
            novo_produto = products(
                nome=produto.nome,
                descricao=produto.descricao,
                preco=produto.preco,
                estoque=produto.estoque,
            )
            self.repository.add(novo_produto)
            self.session.commit()
            self.session.refresh(novo_produto)
        except Exception as e:
            self.session.rollback()
            raise HTTPException(
                status_code=500,
                detail=f"erro ao criar pedido. Erro: {e}",
            )

        return novo_produto

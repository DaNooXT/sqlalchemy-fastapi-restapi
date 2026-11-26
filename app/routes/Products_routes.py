from fastapi import APIRouter, Depends
from app.core.dependencies import create_session
from app.schemas.Product_eschema import ProductEschemaResponse
from app.schemas.Product_eschema import ProductEschemaUpdate
from app.services.product_service import ProductService

products_route = APIRouter(prefix="/products", tags=["products"])


@products_route.get("/list_products", response_model=list[ProductEschemaResponse])
async def list_products(session = Depends(create_session)):
    return ProductService(session).list_products()


@products_route.post("/edit_product/{product_id}", response_model=ProductEschemaResponse)
async def edit_product(product_id: int, product: ProductEschemaUpdate, session = Depends(create_session)):
    return ProductService(session).edit_product(product_id, product)


@products_route.post("/create_product", response_model=ProductEschemaResponse)
async def create_product(produto: ProductEschemaUpdate, session = Depends(create_session)):
    return ProductService(session).create_product(produto)
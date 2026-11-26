from fastapi import APIRouter, Depends
from app.core.dependencies import create_session
from app.schemas.Orders_eschema import OrderCreateEschema
from app.schemas.Orders_eschema import OrdersEschemas
from app.services.order_service import OrderService

order_route = APIRouter(prefix="/order", tags=["order"])

@order_route.post("/create_order", response_model=OrdersEschemas)
async def create_order(pedido: OrderCreateEschema, session = Depends(create_session)):
    return OrderService(session).create_order(pedido)
    

@order_route.get("/get_order/{order_id}", response_model=OrdersEschemas)
async def get_order(order_id: int, session = Depends(create_session)):
    return OrderService(session).get_order(order_id)


@order_route.get("/list_order", response_model=list[OrdersEschemas])
async def list_order(session = Depends(create_session)):
    return OrderService(session).list_orders()
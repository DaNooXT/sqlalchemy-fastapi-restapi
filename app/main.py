from fastapi import FastAPI

App = FastAPI()

from app.routes.auth_routes import auth_route
from app.routes.order_routes import order_route
from app.routes.Products_routes import products_route

App.include_router(auth_route)
App.include_router(order_route)
App.include_router(products_route)

#uvicorn app.main:App --reload
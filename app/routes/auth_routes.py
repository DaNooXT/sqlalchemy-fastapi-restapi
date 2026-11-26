from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm  
from sqlalchemy.orm import Session
from app.database.models import users
from app.schemas.Users_eschema import UserSchemaCreate, UserResponseEschema, UserEschemaLogin
from app.core.dependencies import create_session, verify_token
from app.services.auth_service import AuthService


auth_route = APIRouter(prefix="/auth", tags=["auth"])


@auth_route.post("/create_user")
async def create_user(usuario: UserSchemaCreate, session: Session = Depends(create_session)):
    return AuthService(session).create_user(usuario)
    

@auth_route.get("/get_user/{usuario_id}")
async def get_user(usuario_id: int, session: Session = Depends(create_session)):
    return AuthService(session).get_user(usuario_id)

 
@auth_route.get("/list_user", response_model=list[UserResponseEschema])
async def list_user(session = Depends(create_session)):
    return AuthService(session).list_users()


@auth_route.post("/login")
async def login (dados: UserEschemaLogin, session: Session = Depends(create_session)):
    return AuthService(session).login(dados)


@auth_route.post("/login-form")
async def login_form (dados_form: OAuth2PasswordRequestForm = Depends(), session: Session = Depends(create_session)):
    return AuthService(session).login_form(dados_form)


@auth_route.get("/refresh")
async def use_refresh_token(
    usuario: users = Depends(verify_token),
    session: Session = Depends(create_session),
):
    return AuthService(session).refresh(usuario)
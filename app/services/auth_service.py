from datetime import datetime, timedelta, timezone

from fastapi import HTTPException
from jose import jwt
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.config import (
    ACCESS_TOKEN_EXPIRE_MINUTES,
    ALGORITHM,
    SECRET_KEY,
    bcrypt_context,
)
from app.database.models import users
from app.repositories.user_repository import UserRepository


class AuthService:
    def __init__(self, session: Session):
        self.repository = UserRepository(session)
        self.session = session

    def create_token(self, dados, tempo_expiracao=timedelta(ACCESS_TOKEN_EXPIRE_MINUTES)):
        expiracao = datetime.now(timezone.utc) + tempo_expiracao

        if tempo_expiracao.total_seconds() <= 0:
            raise ValueError("tempo invalido")

        dados_token = {
            "sub": str(dados),
            "exp": expiracao,
        }

        return jwt.encode(dados_token, SECRET_KEY, algorithm=ALGORITHM)

    def authenticate_user(self, email, senha):
        usuario = self.repository.get_by_email(email)

        if not usuario:
            raise HTTPException(status_code=400, detail="Email ou senha invalidos")

        if not bcrypt_context.verify(senha, usuario.senha):
            raise HTTPException(status_code=400, detail="Email ou senha invalidos")

        return usuario

    def create_user(self, usuario):
        novo_existente = self.repository.get_by_email(usuario.email)

        if novo_existente:
            raise HTTPException(status_code=400, detail="Usuario ja existente")

        senha_criptografada = bcrypt_context.hash(usuario.senha)
        novo_usuario = users(
            nome=usuario.nome,
            email=usuario.email,
            senha=senha_criptografada,
        )

        try:
            self.repository.add(novo_usuario)
            self.session.commit()
        except SQLAlchemyError:
            self.session.rollback()
            raise HTTPException(status_code=500, detail="Erro ao criar usuario")

        return {"mensagem": "Usuario cadrastrado com sucesso"}

    def get_user(self, usuario_id: int):
        usuario = self.repository.get_by_id(usuario_id)

        if not usuario:
            raise HTTPException(status_code=400, detail="Usuario inexistente")

        return usuario

    def list_users(self):
        return self.repository.list_all()

    def login(self, dados):
        usuario = self.authenticate_user(dados.email, dados.senha)

        if not usuario:
            raise HTTPException(status_code=400, detail="Usuario inexistente")

        access_token = self.create_token(usuario.id)
        refresh_token = self.create_token(
            usuario.id,
            tempo_expiracao=timedelta(days=7),
        )

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "type_token": "bearer",
        }

    def login_form(self, dados_form):
        usuario = self.authenticate_user(dados_form.username, dados_form.password)

        if not usuario:
            raise HTTPException(status_code=400, detail="Usuario inexistente")

        access_token = self.create_token(usuario.id)

        return {
            "access_token": access_token,
            "type_token": "bearer",
        }

    def refresh(self, usuario):
        access_token = self.create_token(usuario.id)

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }

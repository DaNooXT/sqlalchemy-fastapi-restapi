from fastapi import Depends, HTTPException
from sqlalchemy.orm import sessionmaker, Session
from app.core.config import SECRET_KEY, ALGORITHM, oauth2_schema
from app.database.session import db
from app.repositories.user_repository import UserRepository
from jose import JWTError, jwt
from jose.exceptions import ExpiredSignatureError


def create_session():
    try:
        Session = sessionmaker(bind=db)
        session = Session()
        yield session
    finally: 
        session.close()


def verify_token (token: str = Depends(oauth2_schema), session: Session = Depends(create_session)):

    try:
        decoded_token = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        usuario_id = decoded_token.get("sub")
    
    except JWTError:
        raise HTTPException(status_code=401, detail="Acesso nagado")
    
    except ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Acesso nagado")
    
    if not usuario_id: 
        raise HTTPException(status_code=401, detail="Acesso nagado")
    
    usuario = UserRepository(session).get_by_id(int(usuario_id))

    if not usuario:
        raise HTTPException(status_code=400, detail="Acesso nageado")
    
    return usuario
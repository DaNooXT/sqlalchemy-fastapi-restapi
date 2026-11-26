import os

from sqlalchemy import create_engine


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_URL = f"sqlite:///{BASE_DIR}/banco.db"
db = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

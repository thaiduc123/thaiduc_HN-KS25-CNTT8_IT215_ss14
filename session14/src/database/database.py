from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
DATA_URL = "mysql+pymysql://root:12345@localhost:3306/py_session10"
engine = create_engine(DATA_URL)
SessionLocal = sessionmaker(
    bind=engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

from app.database.base import Base
from sqlalchemy import Column, String, Integer, Float
class Product(Base):
    __tablename__ ="products"
    id = Column(Integer, autoincrement=True, primary_key=True)
    name = Column(String(100), nullable= False)
    price = Column(Float, nullable= False)
    
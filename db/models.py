from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from db.database import Base


class Goods(Base):
    __tablename__ = 'goods'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    price = Column(Integer, nullable=False)
    img_url = Column(String(255), nullable=False)
    
    baskets = relationship("Basket", back_populates="goods")


class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    tg_id = Column(String(255), nullable=False)
    status = Column(String(255), nullable=False)
    
    baskets = relationship("Basket", back_populates="user")


class Basket(Base):
    __tablename__ = 'basket'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    id_user = Column(Integer, ForeignKey('users.id'), nullable=False)
    id_goods = Column(Integer, ForeignKey('goods.id'), nullable=False)
    quantity = Column(Integer, nullable=False, default=1)
    
    user = relationship("User", back_populates="baskets")
    goods = relationship("Goods", back_populates="baskets")
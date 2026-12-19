
from sqlalchemy import Column, Integer, String, ForeignKey, JSON
from sqlalchemy.orm import relationship

from app.db.base import Base


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, default=1, nullable=False)
    shipping_address = Column(String, nullable=False)
    total = Column(Integer, nullable=False)
    status = Column(String, default="pending")

    items = relationship("OrderItem", back_populates="order")

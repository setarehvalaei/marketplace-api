
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False)
    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=False)
    sold_count = Column(Integer, default=0)
    stock = Column(Integer, default=0)

    vendor = relationship("Vendor", back_populates="products")

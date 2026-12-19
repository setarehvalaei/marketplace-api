
from sqlalchemy.orm import Session

from app.models import Product


def find_product(db: Session, product_id: int):
    return db.query(Product).filter(
        Product.id == product_id
    ).first()

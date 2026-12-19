
from sqlalchemy.orm import Session

from app.models import CartItem


def get_user_cart(db: Session, user_id: int = 1):
    return db.query(CartItem).filter(
        CartItem.user_id == user_id
    ).all()


def calculate_cart_total(cart):
    total = 0

    for item in cart:
        total += item.product.price * item.quantity

    return total

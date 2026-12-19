
from sqlalchemy.orm import Session

from app.models import Order, OrderItem
from app.services.cart_service import get_user_cart


def create_order(
    db: Session,
    shipping_address: str,
    user_id: int = 1
):
    cart = get_user_cart(db, user_id)

    if not cart:
        raise ValueError("Cart is empty")

    order_items = []
    total = 0

    # Check all products and stock before changing anything
    for item in cart:
        product = item.product

        if not product:
            raise ValueError("Product not found")

        if item.quantity > product.stock:
            raise ValueError("Not enough stock")

        subtotal = product.price * item.quantity
        total += subtotal

        order_items.append({
            "product_id": product.id,
            "product_name": product.name,
            "vendor_id": product.vendor_id,
            "quantity": item.quantity,
            "unit_price": product.price,
            "subtotal": subtotal
        })

    try:
        # Create the order
        order = Order(
            user_id=user_id,
            shipping_address=shipping_address,
            total=total,
            status="pending"
        )

        db.add(order)
        db.flush()

        # Save order items and update stock
        for item_data, cart_item in zip(order_items, cart):
            order_item = OrderItem(
                order_id=order.id,
                **item_data
            )

            db.add(order_item)

            cart_item.product.stock -= cart_item.quantity

        # Remove cart items after successful order creation
        for cart_item in cart:
            db.delete(cart_item)

        db.commit()
        db.refresh(order)

        return order

    except Exception:
        db.rollback()
        raise

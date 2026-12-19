
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models import CartItem
from app.schemas.cart import CartItemCreate, CartItemUpdate
from app.services.cart_service import (
    get_user_cart,
    calculate_cart_total
)
from app.services.product_service import find_product


router = APIRouter(prefix="/cart", tags=["Cart"])


@router.get("/")
def get_cart(db: Session = Depends(get_db)):
    cart = get_user_cart(db)

    items = [
        {
            "id": item.id,
            "product_id": item.product_id,
            "quantity": item.quantity
        }
        for item in cart
    ]

    return {
        "items": items,
        "total": calculate_cart_total(cart)
    }


@router.post("/items", status_code=201)
def add_cart_item(
    item: CartItemCreate,
    db: Session = Depends(get_db)
):
    product = find_product(db, item.product_id)

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    cart_item = db.query(CartItem).filter(
        CartItem.user_id == 1,
        CartItem.product_id == item.product_id
    ).first()

    if cart_item:
        new_quantity = cart_item.quantity + item.quantity
    else:
        new_quantity = item.quantity

    if new_quantity > product.stock:
        raise HTTPException(
            status_code=400,
            detail="Not enough stock"
        )

    if cart_item:
        cart_item.quantity = new_quantity
    else:
        cart_item = CartItem(
            user_id=1,
            product_id=item.product_id,
            quantity=item.quantity
        )
        db.add(cart_item)

    db.commit()
    db.refresh(cart_item)

    return {
        "id": cart_item.id,
        "product_id": cart_item.product_id,
        "quantity": cart_item.quantity
    }


@router.patch("/items/{item_id}")
def update_cart_item(
    item_id: int,
    item: CartItemUpdate,
    db: Session = Depends(get_db)
):
    cart_item = db.query(CartItem).filter(
        CartItem.id == item_id,
        CartItem.user_id == 1
    ).first()

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    product = find_product(db, cart_item.product_id)

    if item.quantity > product.stock:
        raise HTTPException(
            status_code=400,
            detail="Not enough stock"
        )

    cart_item.quantity = item.quantity

    db.commit()
    db.refresh(cart_item)

    return {
        "id": cart_item.id,
        "product_id": cart_item.product_id,
        "quantity": cart_item.quantity
    }


@router.delete("/items/{item_id}")
def delete_cart_item(
    item_id: int,
    db: Session = Depends(get_db)
):
    cart_item = db.query(CartItem).filter(
        CartItem.id == item_id,
        CartItem.user_id == 1
    ).first()

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    db.delete(cart_item)
    db.commit()

    return {"message": "Cart item removed successfully"}

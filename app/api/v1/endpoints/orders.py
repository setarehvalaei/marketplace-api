
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models import Order
from app.schemas.order import CheckoutRequest
from app.services.order_service import create_order


router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/", status_code=201)
def checkout(
    request: CheckoutRequest,
    db: Session = Depends(get_db)
):
    try:
        return create_order(
            db=db,
            shipping_address=request.shipping_address
        )

    except ValueError as error:
        if str(error) == "Cart is empty":
            raise HTTPException(status_code=400, detail=str(error))

        if str(error) == "Product not found":
            raise HTTPException(status_code=404, detail=str(error))

        if str(error) == "Not enough stock":
            raise HTTPException(status_code=400, detail=str(error))

        raise


@router.get("/")
def get_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()


@router.get("/{order_id}")
def get_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(
        Order.id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order

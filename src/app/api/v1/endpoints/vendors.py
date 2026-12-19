
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models import Vendor, Product
from app.services.vendor_service import find_vendor


router = APIRouter(prefix="/vendors", tags=["Vendors"])


@router.get("/")
def get_vendors(db: Session = Depends(get_db)):
    return db.query(Vendor).all()


@router.get("/popular")
def get_popular_vendors(db: Session = Depends(get_db)):
    return db.query(Vendor).order_by(
        Vendor.customer_count.desc()
    ).all()


@router.get("/{vendor_id}/products")
def get_vendor_products(
    vendor_id: int,
    db: Session = Depends(get_db)
):
    vendor = find_vendor(db, vendor_id)

    if not vendor:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    return db.query(Product).filter(
        Product.vendor_id == vendor_id
    ).all()

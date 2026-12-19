
from sqlalchemy.orm import Session

from app.models import Vendor


def find_vendor(db: Session, vendor_id: int):
    return db.query(Vendor).filter(
        Vendor.id == vendor_id
    ).first()

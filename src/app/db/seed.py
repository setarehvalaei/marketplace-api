
from app.db.database import SessionLocal
from app.models import Vendor, Product

def seed_data():
    db = SessionLocal()

    try:
        # Create vendors
        vendors = [
            Vendor(id=1, name="Tech Store", customer_count=100),
            Vendor(id=2, name="Digital Shop", customer_count=200)
        ]

        for vendor in vendors:
            if db.get(Vendor, vendor.id) is None:
                db.add(vendor)

        db.flush()

        # Create products
        products = [
            Product(
                id=1,
                name="Laptop",
                price=50000,
                vendor_id=1,
                sold_count=20,
                stock=10
            ),
            Product(
                id=2,
                name="Headphones",
                price=2000,
                vendor_id=2,
                sold_count=50,
                stock=15
            )
        ]

        for product in products:
            if db.get(Product, product.id) is None:
                db.add(product)

        db.commit()
        print("Initial data inserted successfully!")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
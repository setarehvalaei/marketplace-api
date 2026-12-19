
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker

from app.main import app as fastapi_app
from app.core.config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD
from app.db.base import Base
from app.db.database import get_db
from app.models import Vendor, Product


TEST_DATABASE_URL = URL.create(
    drivername="postgresql+psycopg",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database="marketplace_test_db"
)

test_engine = create_engine(TEST_DATABASE_URL)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False
)


@pytest.fixture
def client():
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    db = TestingSessionLocal()

    try:
        vendor1 = Vendor(
            id=1,
            name="Tech Store",
            customer_count=100
        )

        vendor2 = Vendor(
            id=2,
            name="Digital Shop",
            customer_count=200
        )

        product1 = Product(
            id=1,
            name="Laptop",
            price=50000,
            vendor_id=1,
            sold_count=20,
            stock=10
        )

        product2 = Product(
            id=2,
            name="Headphones",
            price=2000,
            vendor_id=2,
            sold_count=50,
            stock=15
        )

        db.add_all([
            vendor1,
            vendor2,
            product1,
            product2
        ])

        db.commit()

    finally:
        db.close()

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    fastapi_app.dependency_overrides[get_db] = override_get_db

    with TestClient(fastapi_app) as test_client:
        yield test_client

    fastapi_app.dependency_overrides.clear()

    Base.metadata.drop_all(bind=test_engine)

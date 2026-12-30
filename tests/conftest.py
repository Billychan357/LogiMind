from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base
from app.models.product import Product
from app.models.order import Order
from app.models.inventory import Inventory, Inbound_record, Outbound_record
from app.models.vehicle import Vehicles
from app.models.warehouse import Warehouse

import pytest

TEST_DATABASE_URL = "sqlite:///:memory:"
test_engine = create_engine(TEST_DATABASE_URL,
                            connect_args={"check_same_thread":False},
                            poolclass=StaticPool)
SessionLocal = sessionmaker(bind=test_engine,expire_on_commit=False)

@pytest.fixture(scope="function")
def session():
    Base.metadata.create_all(test_engine)
    try:
        with SessionLocal() as session:
            yield session
    finally:
        Base.metadata.drop_all(test_engine)


    

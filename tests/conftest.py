from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base
from app.models.product import Product
from app.models.order import Order
from app.models.inventory import Inventory, Inbound_record, Outbound_record
from app.models.vehicle import Vehicles
from app.models.warehouse import Warehouse
from app.main import app
from app.database import get_db
from app import redis_utils

import pytest
import fakeredis

TEST_DATABASE_URL = "sqlite:///:memory:"
test_engine = create_engine(TEST_DATABASE_URL,
                            connect_args={"check_same_thread":False},
                            poolclass=StaticPool)
SessionLocal = sessionmaker(bind=test_engine,expire_on_commit=False)

def override_get_db():
    db = SessionLocal() 
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="function")
def session():
    Base.metadata.create_all(test_engine)
    try:
        with SessionLocal() as session:
            yield session
    finally:
        Base.metadata.drop_all(test_engine)

@pytest.fixture
def fake_redis(monkeypatch):
    fake = fakeredis.FakeRedis(decode_responses=True)
    monkeypatch.setattr(redis_utils,"r",fake)
    yield fake
    fake.flushall()


    

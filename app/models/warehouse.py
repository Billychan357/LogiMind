from sqlalchemy import String,Float
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base 

class Warehouse(Base):
    __tablename__ = "warehouses"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50),index=True,unique=True)
    location_lat: Mapped[float] = mapped_column(Float)
    location_lng: Mapped[float] = mapped_column(Float)
    capacity: Mapped[int] = mapped_column(default=0)
from sqlalchemy import ForeignKey,Index 
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

from app.database import Base

class Vehicles(Base):
    __tablename__ = "vehicles"

    id: Mapped[int] = mapped_column(primary_key=True)
    warehouse_id: Mapped[int] = mapped_column(ForeignKey("warehouses.id"),index=True)
    capacity:Mapped[int] = mapped_column(default=0)
    created_at: Mapped[datetime] = mapped_column(default=datetime.now)
    max_orders: Mapped[int] = mapped_column()

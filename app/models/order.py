from sqlalchemy import String,Float,Index,ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

from app.database import Base 

class Order(Base):
    __tablename__ = "orders"
    __table_args__ = (
        Index("idx_order_with_prod","warehouse_id","product_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    warehouse_id: Mapped[int] =  mapped_column(ForeignKey("warehouses.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    customer_name: Mapped[str] = mapped_column(String(100),index=True)
    dest_lat: Mapped[float] = mapped_column(Float)
    dest_lng: Mapped[float] = mapped_column(Float)
    quantity: Mapped[int] = mapped_column(default=0)
    status: Mapped[str] = mapped_column(String(20),default="pending")
    created_at: Mapped[datetime] = mapped_column(default=datetime.now)
    

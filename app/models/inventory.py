from sqlalchemy import ForeignKey,Index 
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

from app.database import Base 

class Inventory(Base):
    __tablename__ = "inventory"
    __table_args__ = (
        Index("idx_inventory_with_prod", "warehouse_id", "product_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    warehouse_id: Mapped[int] =  mapped_column(ForeignKey("warehouses.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    quantity: Mapped[int] = mapped_column(default=0)
    slot_location: Mapped[str] = mapped_column(index=True)

class Inbound_record(Base):
    __tablename__ = "inbound_record"
    __table_args__ = (
        Index("idx_inbound_with_prod","warehouse_id","product_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    warehouse_id: Mapped[int] =  mapped_column(ForeignKey("warehouses.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    quantity: Mapped[int] = mapped_column(default=0)
    slot_location: Mapped[str] = mapped_column(index=True)
    created_at: Mapped[datetime] = mapped_column(default=datetime.now)

class Outbound_record(Base):
    __tablename__ = "outbound_record"
    __table_args__ = (
        Index("idx_outbound_with_prod","warehouse_id","product_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    warehouse_id: Mapped[int] =  mapped_column(ForeignKey("warehouses.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    quantity: Mapped[int] = mapped_column(default=0)
    created_at: Mapped[datetime] = mapped_column(default=datetime.now)
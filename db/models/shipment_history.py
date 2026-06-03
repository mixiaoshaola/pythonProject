from typing import Optional
from sqlalchemy import BigInteger, String, DECIMAL, Boolean, TIMESTAMP, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from datetime import datetime

class Base(DeclarativeBase):
    pass

class ShipmentHistory(Base):
    __tablename__ = 'shipment_history'

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(BigInteger, nullable=False)
    goods: Mapped[Optional[str]] = mapped_column(String(255))
    from_warehouse: Mapped[Optional[str]] = mapped_column(String(255))
    to_warehouse: Mapped[Optional[str]] = mapped_column(String(255))
    route: Mapped[Optional[str]] = mapped_column(String(255))
    cost: Mapped[Optional[float]] = mapped_column(DECIMAL(10, 2))
    risk: Mapped[Optional[str]] = mapped_column(String(50))
    success: Mapped[Optional[bool]] = mapped_column(Boolean)
    created_at: Mapped[Optional[datetime]] = mapped_column(
        TIMESTAMP,
        server_default=text('NOW()')
    )

    def __repr__(self) -> str:
        return f"<ShipmentHistory(id={self.id}, user_id={self.user_id}, created_at={self.created_at})>"
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (DateTime, ForeignKey, ForeignKeyConstraint, Numeric,
                        String, UniqueConstraint, func)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(255), unique=True)


class Recipient(Base):
    __tablename__ = "recipients"
    __table_args__ = (UniqueConstraint("id", "customer_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"))
    full_name: Mapped[str | None] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(255), unique=True)


class Transfer(Base):
    __tablename__ = "transfers"
    __table_args__ = (
        ForeignKeyConstraint(["customer_id", "recipient_id"],
                             ["recipients.customer_id", "recipients.id"]),
    )

    transfer_id: Mapped[int] = mapped_column(primary_key=True)
    customer_id: Mapped[int]
    recipient_id: Mapped[int]
    amount: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    fee: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    # The database column is called "statuses"
    status: Mapped[str] = mapped_column("statuses", String(10), server_default="PENDING")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),
                                                 server_default=func.now())

    @property
    def total(self) -> Decimal:
        # Not stored in the database, so calculate it
        return self.amount + self.fee

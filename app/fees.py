"""
Wiremit Transfers Service

This service allows customers to send money in USD to recipients they have
previously saved.

Business Rules:
    1. Customers can transfer between USD 10.00 and USD 1,000.00.
    2. Wiremit charges a transaction fee of 3% of the transfer amount.
    3. The minimum transaction fee is USD 2.00.
    4. The customer pays the transfer amount plus the transaction fee.
    5. Transfers are saved with a PENDING status.

Development Instructions:
    - Complete the tasks in the specified order.
    - Prioritise a small, functional, and well-documented service over an
      incomplete implementation with many features.
    - Document any unfinished tasks or known limitations in the README file
"""

from decimal import ROUND_HALF_UP, Decimal
from typing import cast
 
from sqlalchemy import CursorResult, update
from sqlalchemy.orm import Session
 
from app.models import Customer, Recipient, Transfer
 
CENT = Decimal("0.01")
 
 
def calculate_fee(amount: Decimal) -> Decimal:
    fee = (amount * Decimal("0.03")).quantize(CENT, rounding=ROUND_HALF_UP)
    return max(fee, Decimal("2.00"))
 
 
def verify_customer(db: Session, customer_id: int) -> None:
    if db.get(Customer, customer_id) is None:
        raise ValueError("Customer does not exist")
 
 
def verify_recipient(db: Session, customer_id: int, recipient_id: int) -> None:
    recipient = db.get(Recipient, recipient_id)
    if recipient is None or recipient.customer_id != customer_id:
        raise ValueError("Recipient not found for this customer")
 
 
def create_transfer(db: Session, customer_id: int, recipient_id: int,
                    amount: Decimal) -> Transfer:
    if not Decimal("10") <= amount <= Decimal("1000"):
        raise ValueError("Amount must be between 10 and 1000")
    verify_customer(db, customer_id)
    verify_recipient(db, customer_id, recipient_id)
    transfer = Transfer(customer_id=customer_id, recipient_id=recipient_id,
                        amount=amount, fee=calculate_fee(amount), status="PENDING")
    db.add(transfer)
    db.commit()
    db.refresh(transfer)
    return transfer
 
 
def change_status(db: Session, transfer_id: int, new_status: str) -> Transfer:
    # Check and update in one statement, so two requests cannot both succeed
    result = cast(CursorResult, db.execute(
        update(Transfer)
        .where(Transfer.transfer_id == transfer_id, Transfer.status == "PENDING")
        .values(status=new_status)
    ))
    if result.rowcount != 1:
        db.rollback()
        raise ValueError("Transfer is not PENDING")
    db.commit()
    return db.get_one(Transfer, transfer_id)
 
 
def cancel_transfer(db: Session, transfer_id: int) -> Transfer:
    return change_status(db, transfer_id, "CANCELLED")
 
 
def pay_transfer(db: Session, transfer_id: int) -> Transfer:
    return change_status(db, transfer_id, "PAID")
 
 
def fail_transfer(db: Session, transfer_id: int) -> Transfer:
    return change_status(db, transfer_id, "FAILED")
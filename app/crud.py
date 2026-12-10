from datetime import datetime
from decimal import Decimal
from typing import Literal
 
from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel
 
# Largest value a PostgreSQL INTEGER can hold
MAX_ID = 2_147_483_647
 
TransferStatus = Literal["PENDING", "PAID", "FAILED", "CANCELLED"]
 
 
class CamelModel(BaseModel):
    # customer_id in Python is customerId in JSON
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True,
                              from_attributes=True)
 
 
class TransferCreate(CamelModel):
    customer_id: int = Field(ge=1, le=MAX_ID)
    recipient_id: int = Field(ge=1, le=MAX_ID)
    amount: Decimal = Field(ge=10, le=1000, decimal_places=2)
 
 
class TransferRead(CamelModel):
    transfer_id: int
    customer_id: int
    recipient_id: int
    amount: Decimal
    fee: Decimal
    total: Decimal
    status: TransferStatus
    created_at: datetime
 
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Path, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy import select, text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Customer, Transfer
from app.crud import MAX_ID, TransferCreate, TransferRead, TransferStatus
from app.fees import cancel_transfer, create_transfer

app = FastAPI(title="Wiremit Transfer API")

DbSession = Annotated[Session, Depends(get_db)]
Id = Annotated[int, Path(ge=1, le=MAX_ID)]


@app.exception_handler(RequestValidationError)
def invalid_input(request: Request, exc: RequestValidationError):
    # FastAPI returns 422 by default; the task asks for 400
    messages = [f"{error['loc'][-1]}: {error['msg']}" for error in exc.errors()]
    return JSONResponse(status_code=400, content={"detail": "; ".join(messages)})


def find_transfer(db: Session, transfer_id: int) -> Transfer:
    transfer = db.get(Transfer, transfer_id)
    if transfer is None:
        raise HTTPException(404, "Transfer not found")
    return transfer


@app.get("/health")
def health(db: DbSession):
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        raise HTTPException(503, "Database is unreachable")
    return {"status": "ok"}


@app.post("/transfers", response_model=TransferRead, status_code=201)
def post_transfer(data: TransferCreate, db: DbSession):
    try:
        return create_transfer(db, data.customer_id, data.recipient_id, data.amount)
    except ValueError as error:
        raise HTTPException(400, str(error))


@app.get("/transfers/{id}", response_model=TransferRead)
def get_transfer(id: Id, db: DbSession):
    return find_transfer(db, id)


@app.patch("/transfers/{id}/cancel", response_model=TransferRead)
def cancel(id: Id, db: DbSession):
    find_transfer(db, id)
    try:
        return cancel_transfer(db, id)
    except ValueError as error:
        raise HTTPException(409, str(error))


@app.get("/customers/{id}/transfers", response_model=list[TransferRead])
def list_transfers(id: Id, db: DbSession, status: TransferStatus | None = None):
    if db.get(Customer, id) is None:
        raise HTTPException(404, "Customer not found")
    query = select(Transfer).where(Transfer.customer_id == id)
    if status:
        query = query.where(Transfer.status == status)
    query = query.order_by(Transfer.created_at.desc(), Transfer.transfer_id.desc())
    return db.scalars(query).all()


@app.get("/", include_in_schema=False)
def home():
    from pathlib import Path as FilePath
    from fastapi.responses import FileResponse
    return FileResponse(FilePath(__file__).parent / "static" / "index.html")

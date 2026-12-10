import os

# Tests use a temporary SQLite database, never your real one
os.environ["DATABASE_URL"] = "sqlite://"

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool


from app.db import get_db
from app.main import app
from app.models import Base, Customer, Recipient


@pytest.fixture
def client():
    engine = create_engine("sqlite://", poolclass=StaticPool,
                           connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    with Session(engine) as db:
        db.add_all([
            Customer(id=1, full_name="Tariro Moyo", email="tariro@example.com"),
            Customer(id=2, full_name="Farai Ncube", email="farai@example.com"),
            Recipient(id=1, customer_id=1, full_name="Nyasha Moyo",
                      email="nyasha@example.com"),
        ])
        db.commit()

    def test_db():
        with Session(engine) as db:
            yield db

    app.dependency_overrides[get_db] = test_db
    yield TestClient(app)
    app.dependency_overrides.clear()


def send(client, amount=100, customer_id=1, recipient_id=1):
    body = {"customerId": customer_id, "recipientId": recipient_id, "amount": amount}
    return client.post("/transfers", json=body)


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_transfer(client):
    response = send(client)
    assert response.status_code == 201
    data = response.json()
    assert (data["fee"], data["total"], data["status"]) == ("3.00", "103.00", "PENDING")


@pytest.mark.parametrize("body", [
    {"amount": 9.99},
    {"amount": 1000.01},
    {"amount": "10.001"},
    {"amount": "abc"},
    {"customer_id": 99},
    {"customer_id": 2},  # recipient belongs to customer 1
])
def test_create_transfer_invalid_input(client, body):
    response = send(client, **body)
    assert response.status_code == 400
    assert response.json()["detail"]


def test_get_missing_transfer(client):
    assert client.get("/transfers/999").status_code == 404


def test_cancel_only_once(client):
    url = f"/transfers/{send(client).json()['transferId']}/cancel"
    assert client.patch(url).json()["status"] == "CANCELLED"
    assert client.patch(url).status_code == 409
    assert client.patch("/transfers/999/cancel").status_code == 404


def test_list_newest_first_with_filter(client):
    first = send(client).json()["transferId"]
    second = send(client, amount=50).json()["transferId"]
    client.patch(f"/transfers/{first}/cancel")

    def ids(query=""):
        response = client.get(f"/customers/1/transfers{query}")
        return [t["transferId"] for t in response.json()]

    assert ids() == [second, first]
    assert ids("?status=CANCELLED") == [first]
    assert client.get("/customers/1/transfers?status=WRONG").status_code == 400
    assert client.get("/customers/99/transfers").status_code == 404

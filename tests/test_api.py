import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

# ── GET all ───────────────────────────────────────────────────
def test_get_all_inventory(client):
    res = client.get("/inventory")
    assert res.status_code == 200
    assert isinstance(res.get_json(), list)

# ── GET one ───────────────────────────────────────────────────
def test_get_one_item(client):
    res = client.get("/inventory/1")
    assert res.status_code == 200
    assert res.get_json()["id"] == 1

def test_get_item_not_found(client):
    res = client.get("/inventory/999")
    assert res.status_code == 404

# ── POST ──────────────────────────────────────────────────────
def test_add_item(client):
    payload = {
        "product_name": "Test Product",
        "brands": "Test Brand",
        "price": 9.99,
        "stock": 10
    }
    res = client.post("/inventory", json=payload)
    assert res.status_code == 201
    assert res.get_json()["product_name"] == "Test Product"

def test_add_item_missing_name(client):
    res = client.post("/inventory", json={"price": 5.00})
    assert res.status_code == 400

# ── PATCH ─────────────────────────────────────────────────────
def test_update_item(client):
    res = client.patch("/inventory/1", json={"price": 5.99})
    assert res.status_code == 200
    assert res.get_json()["price"] == 5.99

def test_update_item_not_found(client):
    res = client.patch("/inventory/999", json={"price": 5.99})
    assert res.status_code == 404

# ── DELETE ────────────────────────────────────────────────────
def test_delete_item(client):
    res = client.delete("/inventory/1")
    assert res.status_code == 200

def test_delete_item_not_found(client):
    res = client.delete("/inventory/999")
    assert res.status_code == 404
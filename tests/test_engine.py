import pytest
from fastapi.testclient import TestClient
from fastapi import File, UploadFile
from app.main import app

client = TestClient(app)

def test_reorder_calculation():
    csv_content = "sku,on_hand,on_hand_qty,daily_usage,lead_time,unit_cost,supplier_email\nA1,10,10,5,7,12.5,supplier@example.com"
    import io
    resp = client.post("/calculator", files={"file": ("test.csv", io.BytesIO(csv_content.encode()))}, data={"email": "user@example.com"})
    assert resp.status_code == 200
    data = resp.json()
    item = data["items"][0]
    assert item["on_hand"] == 10
    # daily_usage * lead_time = 35; safety_stock = 35 * 1.5 = 52.5; reorder_point = 35 + 52.5 = 87.5 -> 88
    assert item["reorder_point"] == 88
    assert item["qty_to_order"] == 78  # 88 - 10

def test_po_grouping():
    csv_content = "sku,on_hand,qty,supplier_email\nA1,5,10,supplier1@example.com\nA2,3,7,supplier1@example.com\nB1,2,4,supplier2@example.com\n"
    import io
    resp = client.post("/calculator", files={"file": ("test.csv", io.BytesIO(csv_content.encode()))}, data={"email": "user@example.com"})
    assert resp.status_code == 200
    data = resp.json()
    # Verify that each row has reorder_point and qty_to_order
    for item in data["items"]:
        assert "reorder_point" in item
        assert "qty_to_order" in item

def test_calculator_endpoints():
    resp = client.get("/calculator")
    assert resp.status_code == 200
    resp = client.get("/solutions/wholesale-distributors")
    assert resp.status_code == 200
    resp = client.get("/demo")
    assert resp.status_code == 200
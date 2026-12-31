
from types import SimpleNamespace

from fastapi.testclient import TestClient

from app.main import app
from app.core.dependencies import get_current_user


test_user = SimpleNamespace(
    id=1,
    email="testuser@example.com",
    role="user",
    is_active=True,
)

app.dependency_overrides[get_current_user] = lambda: test_user

client = TestClient(app)


def test_scan_pii_api():
    response = client.post(
        "/api/v1/pii/scan",
        json={
            "text": (
                "Customer phone is 9876543210 "
                "and email is rahul@example.com"
            )
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["entities_detected"] == 2
    assert data["entities"][0]["entity_type"] == "PHONE"
    assert data["entities"][1]["entity_type"] == "EMAIL"


def test_mask_pii_api():
    response = client.post(
        "/api/v1/pii/mask",
        json={
            "text": (
                "Customer phone is 9876543210 "
                "and email is rahul@example.com"
            )
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["entities_detected"] == 2

    assert data["masked_text"] == (
        "Customer phone is [PHONE_1] "
        "and email is [EMAIL_1]"
    )


def test_scan_rejects_empty_text():
    response = client.post(
        "/api/v1/pii/scan",
        json={"text": ""},
    )

    assert response.status_code == 422


def test_mask_rejects_empty_text():
    response = client.post(
        "/api/v1/pii/mask",
        json={"text": ""},
    )

    assert response.status_code == 422


def test_scan_requires_authentication():
    app.dependency_overrides.clear()

    response = client.post(
        "/api/v1/pii/scan",
        json={"text": "Phone: 9876543210"},
    )

    assert response.status_code == 401

    app.dependency_overrides[get_current_user] = lambda: test_user

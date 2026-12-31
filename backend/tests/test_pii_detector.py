
import pytest

from app.pii.detector import detect_pii


def test_detect_all_supported_pii_types():
    text = (
        "Phone: 9876543210, "
        "Email: rahul@example.com, "
        "PAN: ABCDE1234F, "
        "Aadhaar: 1234 5678 9012, "
        "UPI: rahul@okaxis, "
        "IFSC: SBIN0001234"
    )

    results = detect_pii(text)

    detected_types = {
        result["entity_type"] for result in results
    }

    expected_types = {
        "PHONE",
        "EMAIL",
        "PAN",
        "AADHAAR",
        "UPI_ID",
        "IFSC",
    }

    assert detected_types == expected_types


def test_detect_multiple_phone_numbers():
    text = "Call 9876543210 or 8765432109."

    results = detect_pii(text)

    phones = [
        result for result in results
        if result["entity_type"] == "PHONE"
    ]

    assert len(phones) == 2


def test_detect_pii_positions():
    text = "Contact: 9876543210"

    results = detect_pii(text)

    phone = results[0]

    assert text[phone["start"]:phone["end"]] == "9876543210"


def test_empty_input():
    assert detect_pii("") == []


def test_no_pii_input():
    text = "Welcome to DPDP Shield privacy platform."

    assert detect_pii(text) == []


def test_invalid_input_type():
    with pytest.raises(TypeError):
        detect_pii(12345)


def test_results_are_sorted_by_position():
    text = "Email rahul@example.com and phone 9876543210"

    results = detect_pii(text)

    positions = [result["start"] for result in results]

    assert positions == sorted(positions)

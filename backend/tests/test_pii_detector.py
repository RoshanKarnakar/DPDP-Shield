
import pytest

from app.pii.detector import detect_pii


def test_detect_all_supported_pii_types():
    text = (
        "Phone: 9876543210, "
        "Email: rahul@example.com, "
        "PAN: ABCPD1234F, "
        "Aadhaar: 2345 6789 0124, "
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


def test_valid_aadhaar_checksum():
    text = "Aadhaar: 2345 6789 0124"

    results = detect_pii(text)

    aadhaar_results = [
        item for item in results
        if item["entity_type"] == "AADHAAR"
    ]

    assert len(aadhaar_results) == 1


def test_invalid_aadhaar_checksum():
    text = "Aadhaar: 1234 5678 9012"

    results = detect_pii(text)

    aadhaar_results = [
        item for item in results
        if item["entity_type"] == "AADHAAR"
    ]

    assert len(aadhaar_results) == 0


def test_valid_pan_individual():
    text = "PAN: ABCPD1234F"

    results = detect_pii(text)

    pan_results = [
        item for item in results
        if item["entity_type"] == "PAN"
    ]

    assert len(pan_results) == 1


def test_valid_pan_company():
    text = "PAN: ABCCD1234C"

    results = detect_pii(text)

    pan_results = [
        item for item in results
        if item["entity_type"] == "PAN"
    ]

    assert len(pan_results) == 1


def test_invalid_pan_category():
    text = "PAN: ABCXD1234F"

    results = detect_pii(text)

    pan_results = [
        item for item in results
        if item["entity_type"] == "PAN"
    ]

    assert len(pan_results) == 0


def test_invalid_pan_format():
    text = "PAN: ABCDE12F34"

    results = detect_pii(text)

    pan_results = [
        item for item in results
        if item["entity_type"] == "PAN"
    ]

    assert len(pan_results) == 0

def test_detect_bank_account():
    text = "Account Number: 123456789012"
    results = detect_pii(text)

    bank_accounts = [
        item for item in results
        if item["entity_type"] == "BANK_ACCOUNT"
    ]

    assert len(bank_accounts) == 1
    assert bank_accounts[0]["value"] == "123456789012"


def test_detect_bank_account_with_acct_label():
    text = "Bank A/C: 1234567890123456"
    results = detect_pii(text)

    bank_accounts = [
        item for item in results
        if item["entity_type"] == "BANK_ACCOUNT"
    ]

    assert len(bank_accounts) == 1
    assert bank_accounts[0]["value"] == "1234567890123456"


def test_ignore_unlabelled_long_number():
    text = "My order number is 123456789012"
    results = detect_pii(text)

    bank_accounts = [
        item for item in results
        if item["entity_type"] == "BANK_ACCOUNT"
    ]

    assert len(bank_accounts) == 0


def test_bank_account_positions():
    text = "Account Number: 123456789012"
    results = detect_pii(text)

    bank_account = next(
        item for item in results
        if item["entity_type"] == "BANK_ACCOUNT"
    )

    assert text[bank_account["start"]:bank_account["end"]] == "123456789012"

def test_order_number_is_not_detected_as_phone():
    text = "My order number is 9876543210"
    results = detect_pii(text)

    assert not any(
        item["entity_type"] == "PHONE"
        for item in results
    )


def test_phone_number_with_call_context():
    text = "Call me at 9876543210"
    results = detect_pii(text)

    assert len(results) == 1
    assert results[0]["entity_type"] == "PHONE"
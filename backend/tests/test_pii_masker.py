
from app.pii.masker import mask_pii


def test_mask_phone_number():
    text = "My phone number is 9876543210."

    result = mask_pii(text)

    assert result["masked_text"] == (
        "My phone number is [PHONE_1]."
    )


def test_mask_email():
    text = "Contact me at rahul@example.com"

    result = mask_pii(text)

    assert result["masked_text"] == (
        "Contact me at [EMAIL_1]"
    )


def test_mask_multiple_entities():
    text = (
        "Phone: 9876543210, "
        "Email: rahul@example.com, "
        "PAN: ABCDE1234F"
    )

    result = mask_pii(text)

    assert result["entities_detected"] == 3

    assert result["masked_text"] == (
        "Phone: [PHONE_1], "
        "Email: [EMAIL_1], "
        "PAN: [PAN_1]"
    )


def test_mask_repeated_entity_type():
    text = "Call 9876543210 or 8765432109"

    result = mask_pii(text)

    assert result["masked_text"] == (
        "Call [PHONE_1] or [PHONE_2]"
    )


def test_no_pii():
    text = "Welcome to DPDP Shield."

    result = mask_pii(text)

    assert result["masked_text"] == text
    assert result["entities_detected"] == 0


def test_original_text_preserved():
    text = "Email: rahul@example.com"

    result = mask_pii(text)

    assert result["original_text"] == text

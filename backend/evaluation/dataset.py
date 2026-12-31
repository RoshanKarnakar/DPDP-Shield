
"""
Synthetic PII evaluation dataset for DPDP Shield.

All values are fictional test data.
Each example contains text and ground-truth PII annotations.

Annotation offsets use Python string character positions:
start is inclusive, end is exclusive.
"""

from typing import TypedDict


class GroundTruthEntity(TypedDict):
    entity_type: str
    value: str
    start: int
    end: int


class EvaluationSample(TypedDict):
    sample_id: str
    text: str
    entities: list[GroundTruthEntity]


def make_entity(
    text: str,
    entity_type: str,
    value: str,
) -> GroundTruthEntity:
    """Create an annotation using the exact value's text position."""

    start = text.find(value)

    if start == -1:
        raise ValueError(
            f"Value {value!r} not found in sample text"
        )

    return {
        "entity_type": entity_type,
        "value": value,
        "start": start,
        "end": start + len(value),
    }


def make_sample(
    sample_id: str,
    text: str,
    annotations: list[tuple[str, str]],
) -> EvaluationSample:
    """Create one sample with ground-truth annotations."""

    entities = [
        make_entity(text, entity_type, value)
        for entity_type, value in annotations
    ]

    return {
        "sample_id": sample_id,
        "text": text,
        "entities": entities,
    }


EVALUATION_DATASET: list[EvaluationSample] = [

    # Phone numbers
    make_sample(
        "phone_001",
        "Contact me at 9876543210",
        [("PHONE", "9876543210")],
    ),

    make_sample(
        "phone_002",
        "Call me on +91 9876543210",
        [("PHONE", "+91 9876543210")],
    ),

    # Email addresses
    make_sample(
        "email_001",
        "Send details to ashutosh@example.com",
        [("EMAIL", "ashutosh@example.com")],
    ),

    make_sample(
        "email_002",
        "Contact support at help@company.in",
        [("EMAIL", "help@company.in")],
    ),

    # PAN numbers
    make_sample(
        "pan_001",
        "PAN: ABCPD1234F",
        [("PAN", "ABCPD1234F")],
    ),

    make_sample(
        "pan_002",
        "Company PAN is ABCCD1234C",
        [("PAN", "ABCCD1234C")],
    ),

    # Aadhaar numbers
    make_sample(
        "aadhaar_001",
        "Aadhaar: 2345 6789 0124",
        [("AADHAAR", "2345 6789 0124")],
    ),

    # IFSC codes
    make_sample(
        "ifsc_001",
        "Bank IFSC: SBIN0001234",
        [("IFSC", "SBIN0001234")],
    ),

    # UPI IDs
    make_sample(
        "upi_001",
        "UPI ID: ashutosh@ybl",
        [("UPI_ID", "ashutosh@ybl")],
    ),

    # Bank account numbers
    make_sample(
        "bank_001",
        "Account Number: 987654321012",
        [("BANK_ACCOUNT", "987654321012")],
    ),

    make_sample(
        "bank_002",
        "Bank A/C: 1234567890123456",
        [("BANK_ACCOUNT", "1234567890123456")],
    ),

    # Multiple PII entities
    make_sample(
        "multiple_001",
        "Contact 9876543210 or email test@example.com",
        [
            ("PHONE", "9876543210"),
            ("EMAIL", "test@example.com"),
        ],
    ),

    # Negative samples: no PII
    make_sample(
        "negative_001",
        "The weather is pleasant today.",
        [],
    ),

    make_sample(
        "negative_002",
        "The project deadline is next Monday.",
        [],
    ),

    make_sample(
        "negative_003",
        "My order number is 9876543210",
        [],
    ),

    # Hard negative samples: similar-looking non-PII values

    make_sample(
        "hard_negative_001",
        "Order number: 9876543210",
        [],
    ),

    make_sample(
        "hard_negative_002",
        "Reference ID: 8765432109",
        [],
    ),

    make_sample(
        "hard_negative_003",
        "Random code: ABCXD1234F",
        [],
    ),

    make_sample(
        "hard_negative_004",
        "Invalid email: user@invalid",
        [],
    ),

    make_sample(
        "hard_negative_005",
        "Unlabelled number: 123456789012",
        [],
    ),

    make_sample(
        "hard_negative_006",
        "Unsupported payment handle: user@unknownbank",
        [],
    ),

    make_sample(
        "hard_negative_007",
        "Ordinary project code: PROJECT2026",
        [],
    ),

    # Hard positive samples: formatting variations

    make_sample(
        "hard_positive_001",
        "Phone: +91-9876543210",
        [("PHONE", "+91-9876543210")],
    ),

    make_sample(
        "hard_positive_002",
        "Email: test.user@example.in",
        [("EMAIL", "test.user@example.in")],
    ),

    make_sample(
        "hard_positive_003",
        "PAN reference: ABCPD1234F",
        [("PAN", "ABCPD1234F")],
    ),

    make_sample(
        "hard_positive_004",
        "Bank account: 123456789012",
        [("BANK_ACCOUNT", "123456789012")],
    ),
]

import re
from typing import TypedDict


class PIIMatch(TypedDict):
    entity_type: str
    value: str
    start: int
    end: int


# Indian PII detection patterns
PII_PATTERNS = {
    "AADHAAR": re.compile(
        r"(?<!\d)(?:\d{4}[\s-]?){2}\d{4}(?!\d)"
    ),

    "PAN": re.compile(
        r"(?<![A-Z0-9])[A-Z]{5}\d{4}[A-Z](?![A-Z0-9])",
        re.IGNORECASE,
    ),

    "PHONE": re.compile(
        r"(?<!\d)(?:\+91[\s-]?|91[\s-]?)?[6-9]\d{9}(?!\d)"
    ),

    "IFSC": re.compile(
        r"(?<![A-Z0-9])[A-Z]{4}0[A-Z0-9]{6}(?![A-Z0-9])",
        re.IGNORECASE,
    ),

    "UPI_ID": re.compile(
        r"(?<![A-Z0-9._-])[A-Z0-9._-]{2,256}"
        r"@(?:oksbi|okaxis|okhdfcbank|okicici|ybl|ibl|"
        r"paytm|upi|axl|apl)(?![A-Z0-9.-])",
        re.IGNORECASE,
    ),

    "EMAIL": re.compile(
        r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b",
        re.IGNORECASE,
    ),
}


def detect_pii(text: str) -> list[PIIMatch]:
    """
    Detect supported PII entities in input text.

    Returns entity type, matched value, and character positions.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    matches: list[PIIMatch] = []

    for entity_type, pattern in PII_PATTERNS.items():

        for match in pattern.finditer(text):

            matches.append({
                "entity_type": entity_type,
                "value": match.group(),
                "start": match.start(),
                "end": match.end(),
            })

    # Prefer more specific matches when patterns overlap.
    matches.sort(
        key=lambda item: (
            item["start"],
            -(item["end"] - item["start"]),
        )
    )

    filtered: list[PIIMatch] = []

    for current in matches:
        overlaps = any(
            current["start"] < existing["end"]
            and current["end"] > existing["start"]
            for existing in filtered
        )

        if not overlaps:
            filtered.append(current)

    return sorted(filtered, key=lambda item: item["start"])

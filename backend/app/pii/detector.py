
import re
from typing import TypedDict


class PIIMatch(TypedDict):
    entity_type: str
    value: str
    start: int
    end: int


# ============================================================
# AADHAAR VERHOEFF CHECKSUM
# ============================================================

D_TABLE = [
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    [1, 2, 3, 4, 0, 6, 7, 8, 9, 5],
    [2, 3, 4, 0, 1, 7, 8, 9, 5, 6],
    [3, 4, 0, 1, 2, 8, 9, 5, 6, 7],
    [4, 0, 1, 2, 3, 9, 5, 6, 7, 8],
    [5, 9, 8, 7, 6, 0, 4, 3, 2, 1],
    [6, 5, 9, 8, 7, 1, 0, 4, 3, 2],
    [7, 6, 5, 9, 8, 2, 1, 0, 4, 3],
    [8, 7, 6, 5, 9, 3, 2, 1, 0, 4],
    [9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
]

P_TABLE = [
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
    [1, 5, 7, 6, 2, 8, 3, 0, 9, 4],
    [5, 8, 0, 3, 7, 9, 6, 1, 4, 2],
    [8, 9, 1, 6, 0, 4, 3, 5, 2, 7],
    [9, 4, 5, 3, 1, 2, 6, 8, 7, 0],
    [4, 2, 8, 6, 5, 7, 3, 9, 0, 1],
    [2, 7, 9, 3, 8, 0, 6, 4, 1, 5],
    [7, 0, 4, 6, 9, 1, 3, 2, 5, 8],
]


def is_valid_aadhaar_checksum(number: str) -> bool:
    """Validate a 12-digit candidate using Verhoeff checksum."""

    if not number.isdigit() or len(number) != 12:
        return False

    if number[0] in "01":
        return False

    checksum = 0

    for index, digit in enumerate(reversed(number)):
        checksum = D_TABLE[checksum][
            P_TABLE[index % 8][int(digit)]
        ]

    return checksum == 0


# ============================================================
# INDIAN PII DETECTION PATTERNS
# ============================================================

PII_PATTERNS = {
    "AADHAAR": re.compile(
        r"(?<!\d)(?:\d{4}[\s-]?){2}\d{4}(?!\d)"
    ),

    "PAN": re.compile(
        r"(?<![A-Z0-9])[A-Z]{3}"
        r"[PCHFABLTJG]"
        r"[A-Z]\d{4}[A-Z]"
        r"(?![A-Z0-9])",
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

    # Bank account detection requires banking context.
    "BANK_ACCOUNT": re.compile(
        r"(?i)\b(?:bank\s+)?(?:account|a/c|acct)"
        r"(?:\s+number)?\s*[:#-]?\s*"
        r"(\d{9,18})\b"
    ),
}


# ============================================================
# CONTEXT-AWARE PERSON DETECTION
# ============================================================

PERSON_CONTEXT_PATTERN = re.compile(
    r"""
    (?:
        \bmy\s+name\s+is\b
        |
        \bname\s*[:=-]
        |
        \bcontact(?:\s+person)?\s*[:=-]
        |
        \bcontact\s+(?=mr\.?|mrs\.?|ms\.?|miss|dr\.?)
        |
        \b(?:mr|mrs|ms|miss|dr)\.?
    )
    \s+
    (
        # Multiple initials followed by a full name.
        (?:(?:[A-Z]\.?)\s+){1,3}
        [A-Z][a-z]+(?:[-'][A-Za-z]+)*
        (?:\s+[A-Z][a-z]*(?:[-'][A-Za-z]+)*){0,2}

        |

        # Regular Latin names.
        [A-Z][a-z]+(?:[-'][A-Za-z]+)*
        (?:\s+[A-Z][a-z]*(?:[-'][A-Za-z]+)*){1,2}

        |

        # Devanagari names.
        [\u0900-\u097F]+
        (?:\s+[\u0900-\u097F]+){1,2}
    )
    """,
    re.IGNORECASE | re.VERBOSE,
)


# Lower number means higher detection priority.
ENTITY_PRIORITY = {
    "BANK_ACCOUNT": 1,
    "AADHAAR": 2,
    "PAN": 3,
    "PHONE": 4,
    "EMAIL": 5,
    "UPI_ID": 6,
    "IFSC": 7,
    "PERSON": 8,
}


# ============================================================
# PHONE NUMBER CONTEXT VALIDATION
# ============================================================

def has_non_phone_context(text: str, start: int) -> bool:
    """
    Identify contextual labels suggesting that a numeric
    value is an identifier rather than a phone number.
    """

    preceding_text = text[max(0, start - 60):start].lower()

    non_phone_contexts = [
        "order number",
        "order no",
        "order id",
        "invoice number",
        "invoice no",
        "invoice id",
        "transaction id",
        "transaction number",
        "transaction no",
        "reference number",
        "reference no",
        "reference id",
        "tracking number",
        "tracking id",
        "account number",
        "account no",
        "account id",
        "customer id",
        "customer number",
        "customer no",
    ]

    return any(
        context in preceding_text
        for context in non_phone_contexts
    )


# ============================================================
# PERSON NAME VALIDATION
# ============================================================

def is_valid_person_name(value: str) -> bool:
    """Validate contextual person-name candidates."""

    name_parts = value.split()

    if len(name_parts) < 2:
        return False

    for part in name_parts:

        # Devanagari does not use uppercase/lowercase.
        if any("\u0900" <= char <= "\u097F" for char in part):
            continue

        # Separate hyphenated components, but preserve apostrophes.
        components = part.rstrip(".").split("-")

        for component in components:

            if not component:
                return False

            # Validate apostrophe-separated surnames.
            if "'" in component:
                apostrophe_parts = component.split("'")

                if len(apostrophe_parts) != 2:
                    return False

                first, second = apostrophe_parts

                if not (
                    len(first) == 1
                    and first.isupper()
                    and second
                    and second[0].isupper()
                    and second[1:].islower()
                ):
                    return False

                continue

            # Allow single-letter initials.
            if len(component) == 1 and component.isupper():
                continue

            # Validate normal name components.
            if not (
                component[0].isupper()
                and component[1:].islower()
            ):
                return False

    return True


# ============================================================
# MAIN PII DETECTOR
# ============================================================

def detect_pii(text: str) -> list[PIIMatch]:
    """
    Detect supported Indian PII entities.

    Aadhaar candidates must pass Verhoeff checksum.
    Bank account candidates require banking context.
    Phone candidates with known non-phone context are skipped.
    Person names require explicit contextual indicators.

    Returns entity type, matched value and character positions.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    matches: list[PIIMatch] = []

    # --------------------------------------------------------
    # PERSON DETECTION
    # --------------------------------------------------------

    for match in PERSON_CONTEXT_PATTERN.finditer(text):

        value = match.group(1).strip()

        if not is_valid_person_name(value):
            continue

        matches.append({
            "entity_type": "PERSON",
            "value": value,
            "start": match.start(1),
            "end": match.end(1),
        })

    # --------------------------------------------------------
    # OTHER PII DETECTION
    # --------------------------------------------------------

    for entity_type, pattern in PII_PATTERNS.items():

        for match in pattern.finditer(text):

            # Capture only the account number, not its label.
            if entity_type == "BANK_ACCOUNT":
                value = match.group(1)
                start = match.start(1)
                end = match.end(1)

            else:
                value = match.group()
                start = match.start()
                end = match.end()

            # Validate Aadhaar checksum.
            if entity_type == "AADHAAR":
                normalized = re.sub(r"[\s-]", "", value)

                if not is_valid_aadhaar_checksum(normalized):
                    continue

            # Exclude numbers with known non-phone context.
            if entity_type == "PHONE" and has_non_phone_context(text, start):
                continue

            matches.append({
                "entity_type": entity_type,
                "value": value,
                "start": start,
                "end": end,
            })

    # --------------------------------------------------------
    # SORT AND REMOVE OVERLAPPING DETECTIONS
    # --------------------------------------------------------

    matches.sort(
        key=lambda item: (
            item["start"],
            ENTITY_PRIORITY.get(item["entity_type"], 99),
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

    return sorted(
        filtered,
        key=lambda item: item["start"],
    )


from app.pii.detector import detect_pii


def mask_pii(text: str) -> dict:
    """
    Detect and replace PII with entity-specific placeholders.

    Placeholder numbering follows the original text order.
    Replacements happen from right to left to preserve positions.
    """

    matches = detect_pii(text)

    counters: dict[str, int] = {}
    replacements = []

    # Assign placeholder numbers in original text order.
    for match in matches:
        entity_type = match["entity_type"]

        counters[entity_type] = counters.get(entity_type, 0) + 1

        placeholder = f"[{entity_type}_{counters[entity_type]}]"

        replacements.append({
            "start": match["start"],
            "end": match["end"],
            "placeholder": placeholder,
        })

    masked_text = text

    # Replace from right to left.
    for replacement in reversed(replacements):
        start = replacement["start"]
        end = replacement["end"]
        placeholder = replacement["placeholder"]

        masked_text = (
            masked_text[:start]
            + placeholder
            + masked_text[end:]
        )

    return {
        "original_text": text,
        "masked_text": masked_text,
        "entities_detected": len(matches),
        "entities": matches,
    }

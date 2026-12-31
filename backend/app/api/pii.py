
from fastapi import APIRouter, Depends

from app.core.dependencies import get_current_user
from app.models import User
from app.schemas.pii import (
    PIIScanRequest,
    PIIScanResponse,
    PIIMaskResponse,
)
from app.pii.detector import detect_pii
from app.pii.masker import mask_pii


router = APIRouter(
    prefix="/pii",
    tags=["PII Protection"],
)


@router.post(
    "/scan",
    response_model=PIIScanResponse,
)
def scan_text(
    request: PIIScanRequest,
    current_user: User = Depends(get_current_user),
):
    matches = detect_pii(request.text)

    entities = [
        {
            "entity_type": match["entity_type"],
            "start": match["start"],
            "end": match["end"],
        }
        for match in matches
    ]

    return {
        "entities_detected": len(entities),
        "entities": entities,
    }


@router.post(
    "/mask",
    response_model=PIIMaskResponse,
)
def mask_text(
    request: PIIScanRequest,
    current_user: User = Depends(get_current_user),
):
    result = mask_pii(request.text)

    entities = [
        {
            "entity_type": match["entity_type"],
            "start": match["start"],
            "end": match["end"],
        }
        for match in result["entities"]
    ]

    return {
        "masked_text": result["masked_text"],
        "entities_detected": result["entities_detected"],
        "entities": entities,
    }


from pydantic import BaseModel, Field


class PIIScanRequest(BaseModel):
    text: str = Field(min_length=1, max_length=50000)


class PIIEntityResponse(BaseModel):
    entity_type: str
    start: int
    end: int


class PIIScanResponse(BaseModel):
    entities_detected: int
    entities: list[PIIEntityResponse]


class PIIMaskResponse(BaseModel):
    masked_text: str
    entities_detected: int
    entities: list[PIIEntityResponse]

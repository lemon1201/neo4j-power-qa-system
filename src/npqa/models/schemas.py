from typing import List, Dict, Any
from pydantic import BaseModel


class QARequest(BaseModel):
    query: str


class QAResponse(BaseModel):
    intent: str
    entities: List[Dict[str, Any]]
    answer: str


class TripleRecord(BaseModel):
    head: str
    relation: str
    tail: str

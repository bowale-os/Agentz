from uuid import UUID

from pydantic import BaseModel
from typing import List


class CandidateInput(BaseModel):
    id: UUID
    name: str
    skills: List[str]
    school: str
    years_of_exp: int
    linkedin_url: str


class EvaluatedCandidate(BaseModel):
    id: UUID
    score: float
    explanation: str



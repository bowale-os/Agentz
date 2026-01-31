from uuid import UUID

from pydantic import BaseModel
from typing import List
from datetime import datetime
from candidate import EvaluatedCandidate

class BiasReport(BaseModel):
    batch_id: UUID
    diversity_score: float
    issues_encountered: List[str]
    recommendations: List[str]
    timestamp: datetime


class EvaluationResult(BaseModel):
    job_id: UUID
    ranked_candidates: List[EvaluatedCandidate]
    audit_report: BiasReport
    processing_time_secs: int
    processing_time_ms: int


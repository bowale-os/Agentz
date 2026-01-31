from uuid import UUID

from pydantic import BaseModel
from typing import List

class JobCreator(BaseModel):
    id: UUID
    role_name: str
    description: str
    required_skills: List[str]
    optional_skills: List[str]
    years_of_exp: int

class JobResponse(BaseModel):
    id: UUID
    role_name: str
    description: str

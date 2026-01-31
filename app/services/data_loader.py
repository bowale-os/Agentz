import os
from typing import List

import json
from uuid import uuid4
from ..models.candidate import CandidateInput
from ..services.storage_cloudant import storage



def convert_resumes_candidateinput(
        file_path: str = f"synthetic_data/resumes.json"
) -> List[CandidateInput]:

        """
        Convert Lethabo's raw JSON to clean CandidateInput objects
        """

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"This file was not found {file_path}")

        with open(file_path, 'r') as f:
            data = json.load(f)


        candidates: List[CandidateInput] = []
        for item in data:
            candidate = CandidateInput(
                id=uuid4(),
                name=item.get("name"),
                skills=item.get("skills", []),
                school=item.get("school", ""),
                years_of_exp=item.get("experience", 0),
                linkedin_url=item.get("linekdin", ""),
            )
            candidates.append(candidate)

        return candidates

def store_candidates_info(
        candidates: List[CandidateInput]
):
    """
    Stores List of CandidateInput in IBM cloud
    :param candidates:
    :return: None
    """
    num_saved = 0
    for candidate in candidates:
        storage.save_candidate()
        num_saved += 1
    print("All candidates were saved")
    return

    




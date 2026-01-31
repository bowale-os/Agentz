import uuid
from typing import Any

from ibmcloudant.cloudant_v1 import CloudantV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from ..core.config import settings

class CloudantStorage(CloudantV1):
    def __init__(self):
        super().__init__(
            authenticator=IAMAuthenticator(settings.CLOUDANT_API_KEY)
        )

        self.set_service_url(f"https://{settings.CLOUDANT_HOST}")
        self.database = settings.CLOUDANT_DATABASE

        self._ensure_database()
        print(f"✅ Cloudant '{self.database}' ready at https://{settings.CLOUDANT_HOST}/{self.database}")


    def _ensure_database(self):
        """Ensure database exists - HANDLE 412 SUCCESS"""
        try:
            response = self.put_database(db=self.database)
            result = response.get_result()
            status = response.get_status_code()

            # ✅ 412 = DATABASE EXISTS = GOOD!
            if status in [201, 202, 412] or result.get('ok'):
                print(f"✅ Database '{self.database}' ready (Status: {status})")
                return True
            else:
                raise Exception(f"DB failed: {result}")

        except Exception as e:
            # ✅ CATCH 412 EXCEPTION = SUCCESS
            if "412" in str(e) or "file_exists" in str(e):
                print(f"✅ Database '{self.database}' already exists!")
                return True
            raise e  # Other errors = real problems



    def serialize_doc(self, doc: dict[str, Any]) -> dict[str, Any]:
        """Recursively convert UUIDs to strings for JSON serialization."""
        for key, value in doc.items():
            if isinstance(value, uuid.UUID):
                doc[key] = str(value)
            elif isinstance(value, dict):
                serialize_doc(value)  # Handle nested dicts
            elif isinstance(value, list):
                doc[key] = [serialize_doc(item) if isinstance(item, dict) else str(item) if isinstance(item, uuid.UUID) else item for item in value]
        return doc

    def save_candidate(self, candidate):
        """Save candidate document."""
        doc = self.serialize_doc(candidate.dict().copy())
        doc["type"] = "candidate"
        doc["_id"] = str(doc["id"])
        print(f"Saving: {doc}")

        response = self.post_document(db=self.database, document=doc)
        result = response.get_result()

        if result.get('ok'):
            print(f"✅ Saved {doc['_id']}")
        else:
            raise Exception(f"Save failed: {result}")


    def get_all_candidates(self):
        """Fetch candidates by type."""
        response = self.post_find(
            db=self.database,
            selector={"type": "candidate"}
        )
        result = response.get_result()
        return result.get('docs', [])

storage = CloudantStorage()
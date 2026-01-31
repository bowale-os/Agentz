from os import name

from app.services.storage_cloudant import CloudantStorage
from app.models.candidate import CandidateInput
from uuid import uuid4

print("🧪 Testing Cloudant Connection...\n")

# 1. CREATE DATABASE + CONNECTION
storage = CloudantStorage()
print("✅ 1. DATABASE READY!\n")

# 2. CREATE DUMMY CANDIDATES (Your resume data!)
dummy_candidates = [
    CandidateInput(
        id=uuid4(),
        name="Daniel Sobowale",
        skills=["Python", "FastAPI", "PostgreSQL"],
        school="Vanderbilt University",
        years_of_exp=2,
        linkedin_url="linkedin.com/in/poire",
    ),
    CandidateInput(
        id=uuid4(),
        name="Joshua Kimmich",
        skills=["JavaScript", "React", "Node.js"],
        school="MIT",
        years_of_exp=3,
        linkedin_url="linkedin.com/in/yee",
    )
]



# Test 2: Save Candidate (implement this next)
print("⏳ 2. SAVING CANDIDATES...")
for candidate in dummy_candidates:
    storage.save_candidate(candidate)
print("✅ 2. CANDIDATES SAVED!\n")



# 3. QUERY ALL CANDIDATES (Nils comparison service)
print("⏳ 3. QUERYING ALL CANDIDATES...")
all_candidates = storage.get_all_candidates()
print(f"✅ 3. FOUND {len(all_candidates)} candidates:")
for candidate in all_candidates:
    print(f"   • {candidate['school']} - {candidate['years_of_exp']}y exp")
print()

print("🎉 CLOUDANT FULLY TESTED!")
print("✅ Database ✓ | Save ✓ | Query ✓ ")
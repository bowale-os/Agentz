# Agentz – IBM Agentic AI Hackathon

## Current Progress (as of January 31, 2026)

### Backend / Data Pipeline
- **Database Client**  
  Fully set up to store applicant information.  
  → Stores records as `CandidateInput` objects (see `models.CandidateInput`)

- **Data Loader**  
  Implemented in `data_loader.py`  
  → Converts incoming JSON applicant data into `CandidateInput` objects  
  → Ready to be used for ingestion / batch processing

### In Progress / Assigned Work
- **Nils** is currently working on:  
  → Comparison logic between rows in the `candidates` table and a given job description  
  → Will enable matching / scoring of candidates against job requirements

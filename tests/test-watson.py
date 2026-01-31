# test_watsonx.py - Save and run this NOW
from ibm_watsonx_ai import APIClient, Credentials
from ibm_watsonx_ai.foundation_models import ModelInference

credentials = Credentials(
    url="https://us-south.ml.cloud.ibm.com",
    api_key="0_JAJXjfyJ1D9Synr1PtkgfHKK-5AQRr1fKxayrBmC5R"
)

client=APIClient(credentials)

# CRITICAL: Set project/space ID (get from your IBM dashboard)
client.set.default_project('55026607-766d-4b28-9313-61c4e0e0eab0')  # From watsonx-Hackathon WS dashboard

# Test resume parsing
prompt = """
Extract skills, school, experience from:
"Vanderbilt CS grad. 2 years Python FastAPI Postgres at startup"
"""

model = ModelInference(
    model_id="ibm/granite-3-2-8b-instruct",
    credentials=credentials,
    project_id='55026607-766d-4b28-9313-61c4e0e0eab0'
)
response = model.generate(
    prompt=prompt
)

print("Skills extracted:", response)
print("✅ watsonx.ai WORKS!")
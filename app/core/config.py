from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    IBM_CLOUD_APIKEY: str
    IBM_PROJECT_ID: str
    WATSONX_URL: Optional[str] = "https://us-south.ml.cloud.ibm.com"


    # === IBM Cloudant Database ===
    CLOUDANT_API_KEY: str
    CLOUDANT_HOST: str
    CLOUDANT_IAM_API_KEY: Optional[str]
    CLOUDANT_DATABASE: str = "screena-db"


    # App settings
    APP_NAME: str = "Screena?"
    DEBUG: bool = True
    VERSION: str = "1.0.0-hackathon"

    class Config:
        env_file = ".env"

settings = Settings()



print(f"🚀 {settings.APP_NAME} v{settings.VERSION}")
print(f"✅ IBM watsonx.ai ready: {settings.WATSONX_URL}")

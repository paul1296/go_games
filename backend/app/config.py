from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Seetings(BaseSettings):
    # Application 
    PROJECT_NAME: str = "Fo Games Bookin System"
    VERSION: str = "0.1.0"
    API_V1_STR: str = "/api/v1"

    # Database
    DATABASE_URL: str

    # Security 
    SECRET_KEY: str
    ALGORITHM: str 
    ACCESS_TOKEN_EXPIRE_MINUTES:int = 30
    REFRESH_TOKEN_EXPIRES_DAYS: int = 7

    
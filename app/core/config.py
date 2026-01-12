from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    PROJECT_NAME: str ="Fabbit"
    VERSION: str = "0.0.1"
    BACKEND_CORS_ORIGINS:  List[str] =["*"]


    class config:
        env_file ='.env'

settings=Settings()
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "AI Document QA"
    upload_folder: str = "uploads"

    class Config:
        env_file = ".env"

settings = Settings()
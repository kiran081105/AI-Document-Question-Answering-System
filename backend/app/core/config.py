from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    app_name: str = "AI Document QA"

    upload_folder: str = "uploads"

    groq_api_key: str

    groq_model: str = "llama-3.3-70b-versatile"

    class Config:
        env_file = ".env"


settings = Settings()
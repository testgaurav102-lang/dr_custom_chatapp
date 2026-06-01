from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Document Agent API"
    APP_VERSION: str = "1.0.0"
    MODEL_NAME: str = "datarobot-deployed-llm"
    DATAROBOT_API_TOKEN: str | None = None
    CHAT_API_URL: str | None = None
    OPENAI_API_KEY: str | None = None

    class Config:
        env_file = ".env"


settings = Settings()

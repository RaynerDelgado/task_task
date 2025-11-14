from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    PROJECT_NAME: str = "Order Calculation System"
    VERSION: str = "1.0.0"

    class Config:
        env_file = ".env"


settings = Settings()

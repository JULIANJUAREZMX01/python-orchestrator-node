"""Configuration and environment settings"""

from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings from environment variables"""

    # Server
    host: str = Field(default="0.0.0.0", env="HOST")
    port: int = Field(default=8010, env="PORT")
    debug: bool = Field(default=False, env="DEBUG")

    # Logging
    log_level: str = Field(default="INFO", env="LOG_LEVEL")

    # Audits
    max_audit_duration: int = Field(default=3600, env="MAX_AUDIT_DURATION")  # seconds
    audit_storage_path: str = Field(default="./reports", env="AUDIT_STORAGE_PATH")

    # Social Listeners
    twitter_api_key: str = Field(default="", env="TWITTER_API_KEY")
    twitter_api_secret: str = Field(default="", env="TWITTER_API_SECRET")
    twitter_bearer_token: str = Field(default="", env="TWITTER_BEARER_TOKEN")

    slack_token: str = Field(default="", env="SLACK_TOKEN")
    slack_app_token: str = Field(default="", env="SLACK_APP_TOKEN")

    github_token: str = Field(default="", env="GITHUB_TOKEN")

    # WASM Analysis
    rust_toolchain_path: str = Field(default="/usr/local/bin", env="RUST_TOOLCHAIN_PATH")

    # Database (optional)
    database_url: str = Field(default="sqlite:///./orchestrator.db", env="DATABASE_URL")

    # Integration with NANOBOT/CATALYST
    nanobot_url: str = Field(default="http://localhost:8000", env="NANOBOT_URL")
    catalyst_url: str = Field(default="http://localhost:8001", env="CATALYST_URL")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()

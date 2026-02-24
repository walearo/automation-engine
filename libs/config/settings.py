"""
Centralised configuration management.

To ensures environment-driven configuration rather than hardcoding
"""

from pydantic import BaseSettings


class Settings(BaseSettings):
    """
    Application configuration loaded from environment variables.
    """

    DB_URL: str
    WATCH_FOLDER: str = "./data/incoming"
    PROCESSED_FOLDER: str = "./data/processed"
    POLL_INTERVAL: int = 10


settings = Settings()
"""
Repository Layer

Handles persistence independently of business logic.
This allows swapping PostgreSQL → API → Data Lake later.
"""

import psycopg2

from libs.config.settings import settings
from libs.logging.logger import get_logger

logger = get_logger("repository")


def get_connection():
    return psycopg2.connect(settings.DB_URL)


def save_document(filename: str, content: str):
    conn = get_connection()

    with conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS documents (
                    id SERIAL PRIMARY KEY,
                    filename TEXT,
                    content TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )

            cur.execute(
                "INSERT INTO documents (filename, content) VALUES (%s, %s)",
                (filename, content),
            )

    conn.close()
    logger.info(f"Persisted document: {filename}")
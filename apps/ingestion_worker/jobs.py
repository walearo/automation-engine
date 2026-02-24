"""
Background Jobs

Executed asynchronously by RQ workers.
"""

from pathlib import Path
import shutil

from extractor import extract_content
from repository import save_document
from libs.config.settings import settings
from libs.logging.logger import get_logger

logger = get_logger("jobs")


def process_document_job(file_path_str: str):
    file_path = Path(file_path_str)

    logger.info(f"Async processing started: {file_path.name}")

    try:
        content = extract_content(file_path)

        if not content:
            raise ValueError("Empty content extracted")

        save_document(file_path.name, content)

        move_to_processed(file_path)

        logger.info(f"Async processing completed: {file_path.name}")

    except Exception as exc:
        logger.exception(f"Async processing failed: {exc}")
        move_to_failed(file_path)


def move_to_processed(file_path: Path):
    processed_dir = Path(settings.PROCESSED_FOLDER)
    processed_dir.mkdir(parents=True, exist_ok=True)
    shutil.move(str(file_path), processed_dir / file_path.name)


def move_to_failed(file_path: Path):
    failed_dir = Path(settings.PROCESSED_FOLDER) / "failed"
    failed_dir.mkdir(parents=True, exist_ok=True)
    shutil.move(str(file_path), failed_dir / file_path.name)
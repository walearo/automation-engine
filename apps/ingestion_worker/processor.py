"""
Processing Pipeline

Defines the lifecycle of a single file:
1. Extract
2. Validate
3. Persist
4. Archive
"""

import shutil
from pathlib import Path

from libs.config.settings import settings
from libs.logging.logger import get_logger
from extractor import extract_content
from repository import save_document

logger = get_logger("processor")


def process_file(file_path: Path):
    logger.info(f"Processing file: {file_path.name}")

    try:
        content = extract_content(file_path)

        if not content:
            logger.warning(f"No content extracted: {file_path.name}")
            move_to_failed(file_path)
            return

        save_document(file_path.name, content)
        move_to_processed(file_path)

        logger.info(f"Successfully processed: {file_path.name}")

    except Exception as exc:
        logger.exception(f"Processing failed: {file_path.name} | {exc}")
        move_to_failed(file_path)


def move_to_processed(file_path: Path):
    processed_dir = Path(settings.PROCESSED_FOLDER)
    processed_dir.mkdir(parents=True, exist_ok=True)
    shutil.move(str(file_path), processed_dir / file_path.name)


def move_to_failed(file_path: Path):
    failed_dir = Path(settings.PROCESSED_FOLDER) / "failed"
    failed_dir.mkdir(parents=True, exist_ok=True)
    shutil.move(str(file_path), failed_dir / file_path.name)
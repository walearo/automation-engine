"""
Ingestion Worker

Continuously polls a directory for new files and sends them
through the processing pipeline.

Designed for deterministic, repeatable background automation.
"""

import time
from pathlib import Path

from libs.config.settings import settings
from libs.logging.logger import get_logger
from queue import document_queue
from jobs import process_document_job

logger = get_logger("ingestion-worker")


def run():
    watch_path = Path(settings.WATCH_FOLDER)
    watch_path.mkdir(parents=True, exist_ok=True)

    logger.info(f"Watching folder: {watch_path}")

    while True:
        for file_path in watch_path.glob("*"):
            if file_path.is_file():
                document_queue.enqueue(
                    process_document_job,
                    str(file_path),
                    retry=3,
                    job_timeout=300
                )
                logger.info(f"Job enqueued: {file_path.name}")

        time.sleep(settings.POLL_INTERVAL)


if __name__ == "__main__":
    run()
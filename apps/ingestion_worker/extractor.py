"""
Content Extraction Module

Designed to be replaceable with:
- AI parsers
- OCR engines
- Structured readers
"""

from pathlib import Path

import pdfplumber
from libs.logging.logger import get_logger

logger = get_logger("extractor")


def extract_content(file_path: Path) -> str:
    logger.info(f"Extracting content from {file_path.name}")

    if file_path.suffix.lower() != ".pdf":
        logger.warning("Unsupported file type")
        return ""

    with pdfplumber.open(file_path) as pdf:
        text = "\n".join(page.extract_text() or "" for page in pdf.pages)

    return text.strip()
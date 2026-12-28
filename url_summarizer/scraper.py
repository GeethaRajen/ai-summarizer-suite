#Ingestion & Cleaning Layer

from pathlib import Path
from urllib.parse import unquote, urlparse

import requests
from bs4 import BeautifulSoup

NOISE_TAGS = ["script", "style", "noscript", "header", "footer", "nav", "aside", "svg"]
REQUEST_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
}


def load_html(source: str) -> str:
    """Fetches raw HTML from a web URL or reads it from a local file path."""
    cleaned_source = source.strip()
    if not cleaned_source:
        raise ValueError("Please provide a web URL or a local file path.")

    parsed = urlparse(cleaned_source)

    # Case 1: Web URL
    if parsed.scheme in ("http", "https"):
        response = requests.get(cleaned_source, headers=REQUEST_HEADERS, timeout=15)
        response.raise_for_status()
        return response.text

    # Case 2: file:// URI or local filesystem path
    local_path_str = unquote(parsed.path) if parsed.scheme == "file" else cleaned_source
    local_path = Path(local_path_str).expanduser().resolve()

    if not local_path.exists():
        raise FileNotFoundError(f"Local file not found: {local_path}")
    if not local_path.is_file():
        raise ValueError(f"Path is a directory, not a file: {local_path}")

    return local_path.read_text(encoding="utf-8", errors="ignore")


def extract_clean_text(raw_html: str) -> str:
    """Parses HTML with BeautifulSoup4, removes noise tags, and returns clean plain text."""
    soup = BeautifulSoup(raw_html, "html.parser")

    for tag in soup(NOISE_TAGS):
        tag.decompose()

    text = soup.get_text(separator="\n")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    clean_text = "\n".join(lines)

    if not clean_text:
        raise ValueError("No readable text could be extracted from the provided source.")

    return clean_text


def scrape_source(source: str) -> str:
    """Orchestrates loading and cleaning text from a local or web source."""
    raw_html = load_html(source)
    return extract_clean_text(raw_html)

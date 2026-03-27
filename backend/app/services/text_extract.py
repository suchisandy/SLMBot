from __future__ import annotations

from io import BytesIO

import requests
from bs4 import BeautifulSoup
from docx import Document
from pypdf import PdfReader


def extract_text_from_bytes(filename: str, data: bytes) -> str:
    name = filename.lower()

    if name.endswith(".pdf"):
        reader = PdfReader(BytesIO(data))
        parts: list[str] = []
        for page in reader.pages:
            parts.append(page.extract_text() or "")
        return "\n".join(parts).strip()

    if name.endswith(".docx"):
        doc = Document(BytesIO(data))
        return "\n".join(p.text for p in doc.paragraphs).strip()

    return data.decode("utf-8", errors="ignore").strip()


def extract_text_from_url(url: str) -> str:
    resp = requests.get(url, timeout=20)
    resp.raise_for_status()
    content_type = resp.headers.get("content-type", "").lower()

    if "text/html" in content_type or url.lower().endswith((".html", ".htm")):
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()
        text = soup.get_text("\n")
        lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
        return "\n".join(lines)

    return resp.text.strip()

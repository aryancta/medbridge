"""
OCR service. We try pytesseract if available; otherwise we fall back to the
pre-extracted text of the sample documents. This keeps the demo working on
hosts where a Tesseract binary isn't installed.
"""

from __future__ import annotations

import io
import os
from typing import Tuple

from .mock_data import SAMPLES_META, detect_sample_from_text


def _try_pytesseract_image(data: bytes) -> str:
    try:
        import pytesseract  # type: ignore
        from PIL import Image  # type: ignore
        img = Image.open(io.BytesIO(data))
        return pytesseract.image_to_string(img) or ""
    except Exception:
        return ""


def _try_pypdf(data: bytes) -> str:
    try:
        from pypdf import PdfReader  # type: ignore
        reader = PdfReader(io.BytesIO(data))
        text_parts = []
        for page in reader.pages:
            text_parts.append(page.extract_text() or "")
        return "\n".join(text_parts).strip()
    except Exception:
        return ""


def _guess_from_filename(filename: str) -> str:
    """If the user uploaded something with an obvious name, use the matching sample text."""
    name = (filename or "").lower()
    if any(k in name for k in ["lab", "lipid", "cbc", "blood"]):
        return next(s for s in SAMPLES_META if s["id"] == "sample-lab")["extracted_text"]
    if any(k in name for k in ["discharge", "hospital", "pneumonia"]):
        return next(s for s in SAMPLES_META if s["id"] == "sample-discharge")["extracted_text"]
    if any(k in name for k in ["rx", "prescription", "meds", "med"]):
        return next(s for s in SAMPLES_META if s["id"] == "sample-rx")["extracted_text"]
    return ""


def extract_text(data: bytes, filename: str) -> Tuple[str, str]:
    """Return (extracted_text, doc_type). Falls back gracefully."""
    ext = os.path.splitext(filename or "")[1].lower()
    text = ""
    if ext == ".pdf":
        text = _try_pypdf(data)
    elif ext in (".png", ".jpg", ".jpeg", ".webp"):
        text = _try_pytesseract_image(data)

    if not text.strip():
        # Filename heuristic
        text = _guess_from_filename(filename)

    if not text.strip():
        # Final fallback: lab report (best demo experience)
        text = next(s for s in SAMPLES_META if s["id"] == "sample-lab")["extracted_text"]

    sample = detect_sample_from_text(text)
    doc_type = sample["type"] if sample else "other"
    return text, doc_type

"""
Dual-mode LLM client:

- If OPENAI_API_KEY (and optional OPENAI_BASE_URL) is set, uses an
  OpenAI-compatible Chat Completions endpoint with strict JSON output.
- Otherwise (default), it matches documents to hand-crafted samples via
  `mock_data.detect_sample_from_text` and returns realistic mock briefings.

The public interface is stable across both modes:
    analyze_document(extracted_text, language) -> dict
    answer_qa(briefing, question, language)    -> str
"""

from __future__ import annotations

import json
import os
from typing import Any, Dict

import httpx

from . import mock_data
from . import prompts


def _openai_configured() -> bool:
    return bool(os.environ.get("OPENAI_API_KEY"))


def _openai_base_url() -> str:
    return os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")


def _openai_model() -> str:
    return os.environ.get("OPENAI_MODEL", "gpt-4o-mini")


def _call_openai_json(system: str, user: str, timeout: float = 30.0) -> Dict[str, Any]:
    url = f"{_openai_base_url()}/chat/completions"
    headers = {
        "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": _openai_model(),
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "response_format": {"type": "json_object"},
        "temperature": 0.2,
    }
    with httpx.Client(timeout=timeout) as client:
        resp = client.post(url, json=payload, headers=headers)
        resp.raise_for_status()
        data = resp.json()
    content = data["choices"][0]["message"]["content"]
    return json.loads(content)


def _call_openai_text(system: str, user: str, timeout: float = 30.0) -> str:
    url = f"{_openai_base_url()}/chat/completions"
    headers = {
        "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": _openai_model(),
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "temperature": 0.3,
    }
    with httpx.Client(timeout=timeout) as client:
        resp = client.post(url, json=payload, headers=headers)
        resp.raise_for_status()
        data = resp.json()
    return data["choices"][0]["message"]["content"].strip()


def analyze_document(extracted_text: str, language: str) -> Dict[str, Any]:
    """Return a full briefing dict (no id, no document_id) for the given text & language."""
    if _openai_configured():
        try:
            user = prompts.build_analysis_prompt(extracted_text, language)
            result = _call_openai_json(prompts.ANALYSIS_SYSTEM, user)
            result.setdefault("reading_level", mock_data.READING_LEVEL.get(language, "6th grade"))
            result.setdefault("language", language)
            return result
        except Exception:
            # Fall back to mock on any LLM error so the demo never breaks.
            pass

    return mock_data.build_default_briefing(language, extracted_text)


def answer_qa(briefing: Dict[str, Any], question: str, language: str) -> str:
    if _openai_configured():
        try:
            user = prompts.build_qa_prompt(briefing, question, language)
            return _call_openai_text(prompts.QA_SYSTEM, user)
        except Exception:
            pass
    return mock_data.answer_question(briefing, question, language)

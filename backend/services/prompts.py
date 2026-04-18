"""Prompt templates used when a real LLM is configured (OPENAI_API_KEY set)."""

from .mock_data import LANGUAGE_META


ANALYSIS_SYSTEM = """You are MedBridge, a careful, empathetic AI that translates medical documents
into plain-language, culturally aware explanations. You ALWAYS output strict JSON that matches the
schema the user provides. You write at a 6th-grade reading level and never invent lab values that
are not in the source text."""


def build_analysis_prompt(extracted_text: str, language: str) -> str:
    lang_name = LANGUAGE_META.get(language, {}).get("name", "English")
    return f"""The document text below was extracted from a real medical document.
Produce a JSON object with this EXACT schema, all user-facing strings in {lang_name}:

{{
  "summary": string,                         // warm, plain-language, 6th-grade reading level, 4-8 sentences
  "glossary": [{{"term": string, "definition": string}}],  // 3-6 medical terms in the doc, defined simply
  "key_values": [{{"term": string, "value": string, "reference_range": string,
                  "severity": "normal"|"borderline"|"urgent", "plain_explanation": string}}],
  "questions": [string],                     // 5-7 specific questions the patient should ask their doctor
  "caregiver_summary": string,               // 4th-grade level, 2-3 sentences, for a family member
  "caregiver_priorities": [string],          // 3 concrete things a caregiver should do
  "caregiver_warnings": [string]             // 2-3 signs to seek emergency care
}}

Rules:
- Do NOT invent any clinical value that is not present in the source.
- Severity must reflect the reference_range (inside=normal, slightly outside=borderline, far outside or dangerous=urgent).
- Keep the tone calm, specific, and human. No hedging like "as an AI".
- Output ONLY the JSON — no prose, no code fences.

--- DOCUMENT TEXT ---
{extracted_text}
--- END DOCUMENT ---
"""


QA_SYSTEM = """You are MedBridge, answering follow-up questions about a specific patient's document.
You stay grounded in the briefing provided. If the answer isn't in the briefing, say so and
suggest they ask their doctor. Answer in 2-4 sentences at a 6th-grade reading level."""


def build_qa_prompt(briefing_dict: dict, question: str, language: str) -> str:
    lang_name = LANGUAGE_META.get(language, {}).get("name", "English")
    return f"""Answer the user's question in {lang_name}, in a warm, plain voice.
Ground everything in the briefing below. Do not make up lab numbers.

BRIEFING:
summary: {briefing_dict.get('summary','')}
key_values: {briefing_dict.get('key_values', [])}
glossary: {briefing_dict.get('glossary', [])}

USER QUESTION: {question}
"""

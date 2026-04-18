from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel


class GlossaryItem(BaseModel):
    term: str
    definition: str


class KeyValue(BaseModel):
    term: str
    value: str
    reference_range: str
    severity: str  # normal | borderline | urgent
    plain_explanation: str


class UploadResponse(BaseModel):
    document_id: str
    extracted_text: str
    language: str
    doc_type: str
    filename: str


class AnalyzeRequest(BaseModel):
    document_id: str
    language: str = "en"


class BriefingOut(BaseModel):
    id: str
    document_id: str
    language: str
    summary: str
    glossary: List[GlossaryItem]
    key_values: List[KeyValue]
    questions: List[str]
    caregiver_summary: str
    caregiver_priorities: List[str]
    caregiver_warnings: List[str]
    reading_level: str
    original_image_url: Optional[str] = None
    filename: Optional[str] = None
    doc_type: Optional[str] = None
    extracted_text: Optional[str] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class QARequest(BaseModel):
    briefing_id: str
    question: str
    language: str = "en"


class QAResponse(BaseModel):
    answer: str


class ShareRequest(BaseModel):
    briefing_id: str


class ShareResponse(BaseModel):
    share_token: str
    url: str


class CaregiverShareOut(BaseModel):
    caregiver_summary: str
    priorities: List[str]
    warnings: List[str]
    doc_type: Optional[str] = None
    language: Optional[str] = None


class SampleDoc(BaseModel):
    id: str
    title: str
    type: str
    thumbnail_url: str
    description: str


class HistoryItem(BaseModel):
    id: str
    document_id: str
    language: str
    summary: str
    doc_type: str
    filename: str
    created_at: datetime

    class Config:
        from_attributes = True

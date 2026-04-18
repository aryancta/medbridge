from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import Document, Briefing
from ..schemas import AnalyzeRequest, BriefingOut
from ..services import llm
from ..services.mock_data import SUPPORTED_LANGUAGES

router = APIRouter(prefix="/api", tags=["analyze"])


def _briefing_to_out(briefing: Briefing, document: Document) -> BriefingOut:
    return BriefingOut(
        id=briefing.id,
        document_id=briefing.document_id,
        language=briefing.language,
        summary=briefing.summary,
        glossary=briefing.glossary or [],
        key_values=briefing.key_values or [],
        questions=briefing.questions or [],
        caregiver_summary=briefing.caregiver_summary,
        caregiver_priorities=briefing.caregiver_priorities or [],
        caregiver_warnings=briefing.caregiver_warnings or [],
        reading_level=briefing.reading_level,
        filename=document.filename,
        doc_type=document.doc_type,
        extracted_text=document.extracted_text,
        original_image_url=f"/api/files/{document.id}",
        created_at=briefing.created_at,
    )


@router.post("/analyze", response_model=BriefingOut)
def analyze(body: AnalyzeRequest, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id == body.document_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    lang = body.language if body.language in SUPPORTED_LANGUAGES else "en"

    # If we've already analyzed this doc in this language, return the cached one.
    existing = (
        db.query(Briefing)
        .filter(Briefing.document_id == doc.id, Briefing.language == lang)
        .first()
    )
    if existing:
        return _briefing_to_out(existing, doc)

    result = llm.analyze_document(doc.extracted_text or "", lang)

    briefing = Briefing(
        document_id=doc.id,
        language=lang,
        summary=result.get("summary", ""),
        glossary=result.get("glossary", []),
        key_values=result.get("key_values", []),
        questions=result.get("questions", []),
        caregiver_summary=result.get("caregiver_summary", ""),
        caregiver_priorities=result.get("caregiver_priorities", []),
        caregiver_warnings=result.get("caregiver_warnings", []),
        reading_level=result.get("reading_level", "6th grade"),
    )
    db.add(briefing)
    db.commit()
    db.refresh(briefing)
    return _briefing_to_out(briefing, doc)

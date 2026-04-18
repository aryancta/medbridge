from fastapi import APIRouter, Depends, Header
from typing import List, Optional
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import Briefing, Document
from ..schemas import HistoryItem

router = APIRouter(prefix="/api", tags=["history"])


@router.get("/history", response_model=List[HistoryItem])
def history(
    session_id: Optional[str] = Header(default=None, alias="session-id"),
    db: Session = Depends(get_db),
):
    q = (
        db.query(Briefing, Document)
        .join(Document, Briefing.document_id == Document.id)
        .order_by(Briefing.created_at.desc())
    )
    if session_id:
        q = q.filter(Document.session_id == session_id)
    q = q.limit(50)
    out: List[HistoryItem] = []
    for briefing, doc in q.all():
        out.append(
            HistoryItem(
                id=briefing.id,
                document_id=briefing.document_id,
                language=briefing.language,
                summary=(briefing.summary or "")[:240],
                doc_type=doc.doc_type,
                filename=doc.filename,
                created_at=briefing.created_at,
            )
        )
    return out

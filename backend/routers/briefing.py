import os
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse, Response
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import Document, Briefing
from ..schemas import BriefingOut
from .analyze import _briefing_to_out

router = APIRouter(prefix="/api", tags=["briefing"])


@router.get("/briefing/{briefing_id}", response_model=BriefingOut)
def get_briefing(briefing_id: str, db: Session = Depends(get_db)):
    briefing = db.query(Briefing).filter(Briefing.id == briefing_id).first()
    if not briefing:
        raise HTTPException(status_code=404, detail="Briefing not found")
    doc = db.query(Document).filter(Document.id == briefing.document_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return _briefing_to_out(briefing, doc)


@router.get("/files/{document_id}")
def get_file(document_id: str, db: Session = Depends(get_db)):
    doc = db.query(Document).filter(Document.id == document_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    if doc.file_path and os.path.exists(doc.file_path):
        return FileResponse(doc.file_path, filename=doc.filename)
    # For samples we don't have a stored file — return 204.
    return Response(status_code=204)

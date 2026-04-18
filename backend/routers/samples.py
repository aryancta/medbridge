import uuid
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import Document
from ..services.mock_data import list_samples, get_sample
from ..schemas import UploadResponse

router = APIRouter(prefix="/api", tags=["samples"])


@router.get("/samples")
def samples():
    return list_samples()


@router.post("/samples/{sample_id}/load", response_model=UploadResponse)
def load_sample(
    sample_id: str,
    language: str = Query("en"),
    session_id: str = Query(""),
    db: Session = Depends(get_db),
):
    sample = get_sample(sample_id)
    if not sample:
        raise HTTPException(status_code=404, detail="Sample not found")

    sid = session_id or str(uuid.uuid4())
    doc = Document(
        session_id=sid,
        filename=f"{sample_id}.txt",
        file_path="",
        extracted_text=sample["extracted_text"],
        doc_type=sample["type"],
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)

    return UploadResponse(
        document_id=doc.id,
        extracted_text=sample["extracted_text"],
        language=language,
        doc_type=sample["type"],
        filename=sample["title"],
    )

import os
import uuid
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from sqlalchemy.orm import Session

from ..db import get_db, DATA_DIR
from ..models import Document
from ..services.ocr import extract_text
from ..schemas import UploadResponse

router = APIRouter(prefix="/api", tags=["upload"])

UPLOAD_DIR = os.path.join(DATA_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

MAX_BYTES = 10 * 1024 * 1024  # 10 MB


@router.post("/upload", response_model=UploadResponse)
async def upload(
    file: UploadFile = File(...),
    language: str = Form("en"),
    session_id: str = Form(""),
    db: Session = Depends(get_db),
):
    data = await file.read()
    if len(data) > MAX_BYTES:
        raise HTTPException(status_code=400, detail="File too large (max 10MB)")
    if not data:
        raise HTTPException(status_code=400, detail="Empty file")

    sid = session_id or str(uuid.uuid4())
    filename = file.filename or "upload.bin"
    safe_name = f"{uuid.uuid4().hex}_{os.path.basename(filename)}"
    file_path = os.path.join(UPLOAD_DIR, safe_name)
    with open(file_path, "wb") as f:
        f.write(data)

    text, doc_type = extract_text(data, filename)

    doc = Document(
        session_id=sid,
        filename=filename,
        file_path=file_path,
        extracted_text=text,
        doc_type=doc_type,
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)

    return UploadResponse(
        document_id=doc.id,
        extracted_text=text,
        language=language,
        doc_type=doc_type,
        filename=filename,
    )

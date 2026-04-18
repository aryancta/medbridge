from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import Briefing, QAMessage
from ..schemas import QARequest, QAResponse
from ..services import llm

router = APIRouter(prefix="/api", tags=["qa"])


@router.post("/qa", response_model=QAResponse)
def ask_question(body: QARequest, db: Session = Depends(get_db)):
    briefing = db.query(Briefing).filter(Briefing.id == body.briefing_id).first()
    if not briefing:
        raise HTTPException(status_code=404, detail="Briefing not found")

    briefing_dict = {
        "summary": briefing.summary,
        "glossary": briefing.glossary or [],
        "key_values": briefing.key_values or [],
    }
    answer = llm.answer_qa(briefing_dict, body.question, body.language)

    msg = QAMessage(
        briefing_id=briefing.id,
        question=body.question,
        answer=answer,
        language=body.language,
    )
    db.add(msg)
    db.commit()
    return QAResponse(answer=answer)

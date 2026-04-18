import secrets
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import Briefing, ShareLink
from ..schemas import ShareRequest, ShareResponse, CaregiverShareOut

router = APIRouter(prefix="/api", tags=["share"])


@router.post("/share", response_model=ShareResponse)
def create_share(body: ShareRequest, db: Session = Depends(get_db)):
    briefing = db.query(Briefing).filter(Briefing.id == body.briefing_id).first()
    if not briefing:
        raise HTTPException(status_code=404, detail="Briefing not found")

    existing = (
        db.query(ShareLink).filter(ShareLink.briefing_id == briefing.id).first()
    )
    if existing:
        token = existing.token
    else:
        token = secrets.token_urlsafe(12)
        link = ShareLink(token=token, briefing_id=briefing.id)
        db.add(link)
        db.commit()

    return ShareResponse(share_token=token, url=f"/share/{token}")


@router.get("/share/{token}", response_model=CaregiverShareOut)
def get_share(token: str, db: Session = Depends(get_db)):
    link = db.query(ShareLink).filter(ShareLink.token == token).first()
    if not link:
        raise HTTPException(status_code=404, detail="Share link not found")
    briefing = db.query(Briefing).filter(Briefing.id == link.briefing_id).first()
    if not briefing:
        raise HTTPException(status_code=404, detail="Briefing not found")
    return CaregiverShareOut(
        caregiver_summary=briefing.caregiver_summary,
        priorities=briefing.caregiver_priorities or [],
        warnings=briefing.caregiver_warnings or [],
        language=briefing.language,
    )

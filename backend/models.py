import uuid
from datetime import datetime
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship

from .db import Base


def gen_uuid() -> str:
    return str(uuid.uuid4())


class Document(Base):
    __tablename__ = "documents"

    id = Column(String, primary_key=True, default=gen_uuid)
    session_id = Column(String, index=True, nullable=False)
    filename = Column(String, nullable=False)
    file_path = Column(String, nullable=False, default="")
    extracted_text = Column(Text, nullable=False, default="")
    doc_type = Column(String, nullable=False, default="other")
    created_at = Column(DateTime, default=datetime.utcnow)

    briefings = relationship("Briefing", back_populates="document", cascade="all, delete")


class Briefing(Base):
    __tablename__ = "briefings"

    id = Column(String, primary_key=True, default=gen_uuid)
    document_id = Column(String, ForeignKey("documents.id"), nullable=False)
    language = Column(String, nullable=False, default="en")
    summary = Column(Text, nullable=False, default="")
    glossary = Column(JSON, nullable=False, default=list)
    key_values = Column(JSON, nullable=False, default=list)
    questions = Column(JSON, nullable=False, default=list)
    caregiver_summary = Column(Text, nullable=False, default="")
    caregiver_priorities = Column(JSON, nullable=False, default=list)
    caregiver_warnings = Column(JSON, nullable=False, default=list)
    reading_level = Column(String, nullable=False, default="6th grade")
    created_at = Column(DateTime, default=datetime.utcnow)

    document = relationship("Document", back_populates="briefings")
    share_links = relationship("ShareLink", back_populates="briefing", cascade="all, delete")
    qa_messages = relationship("QAMessage", back_populates="briefing", cascade="all, delete")


class ShareLink(Base):
    __tablename__ = "share_links"

    token = Column(String, primary_key=True)
    briefing_id = Column(String, ForeignKey("briefings.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    briefing = relationship("Briefing", back_populates="share_links")


class QAMessage(Base):
    __tablename__ = "qa_messages"

    id = Column(String, primary_key=True, default=gen_uuid)
    briefing_id = Column(String, ForeignKey("briefings.id"), nullable=False)
    question = Column(Text, nullable=False)
    answer = Column(Text, nullable=False)
    language = Column(String, nullable=False, default="en")
    created_at = Column(DateTime, default=datetime.utcnow)

    briefing = relationship("Briefing", back_populates="qa_messages")

from sqlalchemy import Column, String, DateTime, Text
from datetime import datetime
from .database import Base
import uuid

class DocumentChunk(Base):
    __tablename__ = "chunks"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    content = Column(Text)
    source_type = Column(String)
    source_id = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

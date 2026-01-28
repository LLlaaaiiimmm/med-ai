import datetime
from sqlalchemy import Column, String, DateTime, ForeignKey, Integer, Boolean, Text
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.core.database import Base

class Alert(Base):
    __tablename__ = "alerts"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    establishment_id = Column(UUID(as_uuid=True), ForeignKey("establishments.id"))
    type = Column(String)  # regulatory, financial, supply, reputation, license
    title = Column(String)
    description = Column(Text)
    status = Column(String, default="active")  # active, completed, closed
    priority = Column(String, default="medium")  # high, medium, low
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    due_date = Column(DateTime, nullable=True)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)
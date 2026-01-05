from sqlalchemy import Column, String, Text, DateTime, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum

from app.database import Base


class InquiryStatus(str, enum.Enum):
    """Inquiry status enumeration."""
    NEW = "new"
    CONTACTED = "contacted"
    CLOSED = "closed"


class Inquiry(Base):
    """Customer inquiry model."""
    
    __tablename__ = "inquiries"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    property_id = Column(UUID(as_uuid=True), ForeignKey("properties.id", ondelete="SET NULL"), index=True)
    
    # Customer information
    customer_name = Column(String(255), nullable=False)
    customer_phone = Column(String(50), nullable=False)
    customer_email = Column(String(255))
    message = Column(Text)
    
    # Status and internal notes
    status = Column(Enum(InquiryStatus), nullable=False, default=InquiryStatus.NEW, index=True)
    internal_notes = Column(Text)
    assigned_to = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), index=True)
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    property = relationship("Property", back_populates="inquiries")
    
    def __repr__(self):
        return f"<Inquiry {self.customer_name} - {self.status}>"

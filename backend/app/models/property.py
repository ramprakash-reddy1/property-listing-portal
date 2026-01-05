from sqlalchemy import Column, String, Text, Numeric, Integer, DateTime, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum

from app.database import Base


class PropertyType(str, enum.Enum):
    """Property type enumeration."""
    HOUSE = "house"
    FLAT = "flat"
    PLOT = "plot"
    COMMERCIAL = "commercial"


class PropertyStatus(str, enum.Enum):
    """Property status enumeration."""
    AVAILABLE = "available"
    SOLD = "sold"
    RENTED = "rented"


class Property(Base):
    """Property listing model."""
    
    __tablename__ = "properties"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    price = Column(Numeric(12, 2), nullable=False, index=True)
    location = Column(String(255), nullable=False, index=True)
    property_type = Column(Enum(PropertyType), nullable=False, index=True)
    status = Column(Enum(PropertyStatus), nullable=False, default=PropertyStatus.AVAILABLE, index=True)
    
    # Additional details
    bedrooms = Column(Integer)
    bathrooms = Column(Integer)
    area_sqft = Column(Integer)
    
    # Metadata
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    images = relationship("PropertyImage", back_populates="property", cascade="all, delete-orphan")
    inquiries = relationship("Inquiry", back_populates="property")
    
    def __repr__(self):
        return f"<Property {self.title}>"


class PropertyImage(Base):
    """Property image model."""
    
    __tablename__ = "property_images"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    property_id = Column(UUID(as_uuid=True), ForeignKey("properties.id", ondelete="CASCADE"), nullable=False, index=True)
    image_url = Column(String(500), nullable=False)
    display_order = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    property = relationship("Property", back_populates="images")
    
    def __repr__(self):
        return f"<PropertyImage {self.id}>"

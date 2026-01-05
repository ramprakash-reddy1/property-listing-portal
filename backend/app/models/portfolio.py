from sqlalchemy import Column, String, Text, Integer, DateTime, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
import enum

from app.database import Base


class ProjectCategory(str, enum.Enum):
    """Portfolio project category enumeration."""
    INTERIOR = "interior"
    EXTERIOR = "exterior"
    COMMERCIAL = "commercial"


class PortfolioProject(Base):
    """Portfolio project model for showcasing completed work."""
    
    __tablename__ = "portfolio_projects"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(255), nullable=False)
    description = Column(Text)
    category = Column(Enum(ProjectCategory), nullable=False, index=True)
    
    # Metadata
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    # Relationships
    images = relationship("ProjectImage", back_populates="project", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<PortfolioProject {self.title}>"


class ProjectImage(Base):
    """Portfolio project image model."""
    
    __tablename__ = "project_images"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    project_id = Column(UUID(as_uuid=True), ForeignKey("portfolio_projects.id", ondelete="CASCADE"), nullable=False, index=True)
    image_url = Column(String(500), nullable=False)
    display_order = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    project = relationship("PortfolioProject", back_populates="images")
    
    def __repr__(self):
        return f"<ProjectImage {self.id}>"

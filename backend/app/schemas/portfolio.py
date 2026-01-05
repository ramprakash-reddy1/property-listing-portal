from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID
from app.models.portfolio import ProjectCategory


class ProjectImageBase(BaseModel):
    """Base project image schema."""
    image_url: str
    display_order: int = 0


class ProjectImageResponse(ProjectImageBase):
    """Schema for project image response."""
    id: UUID
    project_id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True


class PortfolioProjectBase(BaseModel):
    """Base portfolio project schema."""
    title: str = Field(..., min_length=5, max_length=255)
    description: Optional[str] = None
    category: ProjectCategory


class PortfolioProjectCreate(PortfolioProjectBase):
    """Schema for creating a new portfolio project."""
    pass


class PortfolioProjectUpdate(BaseModel):
    """Schema for updating portfolio project."""
    title: Optional[str] = Field(None, min_length=5, max_length=255)
    description: Optional[str] = None
    category: Optional[ProjectCategory] = None


class PortfolioProjectResponse(PortfolioProjectBase):
    """Schema for portfolio project response."""
    id: UUID
    created_by: Optional[UUID]
    created_at: datetime
    updated_at: datetime
    images: List[ProjectImageResponse] = []
    
    class Config:
        from_attributes = True


class PortfolioListResponse(BaseModel):
    """Schema for paginated portfolio list response."""
    data: List[PortfolioProjectResponse]
    total: int
    page: int
    page_size: int
    total_pages: int

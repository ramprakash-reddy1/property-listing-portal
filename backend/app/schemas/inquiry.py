from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from uuid import UUID
from app.models.inquiry import InquiryStatus


class InquiryBase(BaseModel):
    """Base inquiry schema."""
    customer_name: str = Field(..., min_length=2, max_length=255)
    customer_phone: str = Field(..., min_length=10, max_length=50)
    customer_email: Optional[EmailStr] = None
    message: Optional[str] = None


class InquiryCreate(InquiryBase):
    """Schema for creating a new inquiry."""
    property_id: Optional[UUID] = None


class InquiryUpdate(BaseModel):
    """Schema for updating inquiry (staff/admin only)."""
    status: Optional[InquiryStatus] = None
    internal_notes: Optional[str] = None
    assigned_to: Optional[UUID] = None


class InquiryResponse(InquiryBase):
    """Schema for inquiry response."""
    id: UUID
    property_id: Optional[UUID]
    status: InquiryStatus
    internal_notes: Optional[str]
    assigned_to: Optional[UUID]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class InquiryListResponse(BaseModel):
    """Schema for paginated inquiry list response."""
    data: list[InquiryResponse]
    total: int
    page: int
    page_size: int
    total_pages: int

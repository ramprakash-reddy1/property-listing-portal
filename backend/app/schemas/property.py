from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID
from decimal import Decimal
from app.models.property import PropertyType, PropertyStatus


class PropertyImageBase(BaseModel):
    """Base property image schema."""
    image_url: str
    display_order: int = 0


class PropertyImageResponse(PropertyImageBase):
    """Schema for property image response."""
    id: UUID
    property_id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True


class PropertyBase(BaseModel):
    """Base property schema."""
    title: str = Field(..., min_length=5, max_length=255)
    description: Optional[str] = None
    price: Decimal = Field(..., gt=0)
    location: str = Field(..., min_length=2, max_length=255)
    property_type: PropertyType
    status: PropertyStatus = PropertyStatus.AVAILABLE
    bedrooms: Optional[int] = Field(None, ge=0)
    bathrooms: Optional[int] = Field(None, ge=0)
    area_sqft: Optional[int] = Field(None, gt=0)


class PropertyCreate(PropertyBase):
    """Schema for creating a new property."""
    pass


class PropertyUpdate(BaseModel):
    """Schema for updating property information."""
    title: Optional[str] = Field(None, min_length=5, max_length=255)
    description: Optional[str] = None
    price: Optional[Decimal] = Field(None, gt=0)
    location: Optional[str] = Field(None, min_length=2, max_length=255)
    property_type: Optional[PropertyType] = None
    status: Optional[PropertyStatus] = None
    bedrooms: Optional[int] = Field(None, ge=0)
    bathrooms: Optional[int] = Field(None, ge=0)
    area_sqft: Optional[int] = Field(None, gt=0)


class PropertyResponse(PropertyBase):
    """Schema for property response."""
    id: UUID
    created_by: Optional[UUID]
    created_at: datetime
    updated_at: datetime
    images: List[PropertyImageResponse] = []
    
    class Config:
        from_attributes = True


class PropertyListResponse(BaseModel):
    """Schema for paginated property list response."""
    data: List[PropertyResponse]
    total: int
    page: int
    page_size: int
    total_pages: int

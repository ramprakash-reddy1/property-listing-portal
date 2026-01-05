from fastapi import APIRouter, Depends, HTTPException, status, Query, UploadFile, File
from sqlalchemy.orm import Session
from typing import Optional, List
from decimal import Decimal
from math import ceil
from app.database import get_db
from app.schemas.property import (
    PropertyCreate, PropertyUpdate, PropertyResponse, 
    PropertyListResponse, PropertyImageResponse
)
from app.models.property import Property, PropertyImage, PropertyType, PropertyStatus
from app.models.user import User
from app.api.deps import get_current_user, require_staff_or_admin
from app.core.storage import storage_service

router = APIRouter(prefix="/properties", tags=["Properties"])


@router.get("", response_model=PropertyListResponse)
def list_properties(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    location: Optional[str] = None,
    property_type: Optional[PropertyType] = None,
    status: Optional[PropertyStatus] = None,
    min_price: Optional[Decimal] = None,
    max_price: Optional[Decimal] = None,
    db: Session = Depends(get_db)
):
    """
    List all properties with filtering and pagination (public endpoint).
    
    Args:
        page: Page number (1-indexed)
        page_size: Number of items per page
        location: Filter by location (partial match)
        property_type: Filter by property type
        status: Filter by status
        min_price: Minimum price filter
        max_price: Maximum price filter
        db: Database session
        
    Returns:
        Paginated list of properties
    """
    query = db.query(Property)
    
    # Apply filters
    if location:
        query = query.filter(Property.location.ilike(f"%{location}%"))
    if property_type:
        query = query.filter(Property.property_type == property_type)
    if status:
        query = query.filter(Property.status == status)
    if min_price is not None:
        query = query.filter(Property.price >= min_price)
    if max_price is not None:
        query = query.filter(Property.price <= max_price)
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    offset = (page - 1) * page_size
    properties = query.order_by(Property.created_at.desc()).offset(offset).limit(page_size).all()
    
    return {
        "data": properties,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": ceil(total / page_size) if total > 0 else 0
    }


@router.get("/{property_id}", response_model=PropertyResponse)
def get_property(property_id: str, db: Session = Depends(get_db)):
    """
    Get property details by ID (public endpoint).
    
    Args:
        property_id: Property UUID
        db: Database session
        
    Returns:
        Property object with images
        
    Raises:
        HTTPException: 404 if property not found
    """
    property_obj = db.query(Property).filter(Property.id == property_id).first()
    
    if not property_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Property not found"
        )
    
    return property_obj


@router.post("", response_model=PropertyResponse, status_code=status.HTTP_201_CREATED)
def create_property(
    property_data: PropertyCreate,
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    Create a new property (staff/admin only).
    
    Args:
        property_data: Property creation data
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Created property object
    """
    new_property = Property(
        **property_data.model_dump(),
        created_by=current_user.id
    )
    
    db.add(new_property)
    db.commit()
    db.refresh(new_property)
    
    return new_property


@router.put("/{property_id}", response_model=PropertyResponse)
def update_property(
    property_id: str,
    property_data: PropertyUpdate,
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    Update property information (staff/admin only).
    
    Args:
        property_id: Property UUID
        property_data: Property update data
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Updated property object
        
    Raises:
        HTTPException: 404 if property not found
    """
    property_obj = db.query(Property).filter(Property.id == property_id).first()
    
    if not property_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Property not found"
        )
    
    # Update fields
    update_data = property_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(property_obj, field, value)
    
    db.commit()
    db.refresh(property_obj)
    
    return property_obj


@router.delete("/{property_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_property(
    property_id: str,
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    Delete a property (staff/admin only).
    
    Args:
        property_id: Property UUID
        current_user: Current authenticated user
        db: Database session
        
    Raises:
        HTTPException: 404 if property not found
    """
    property_obj = db.query(Property).filter(Property.id == property_id).first()
    
    if not property_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Property not found"
        )
    
    # Delete associated images from storage
    for image in property_obj.images:
        storage_service.delete_file(image.image_url)
    
    db.delete(property_obj)
    db.commit()
    
    return None


@router.post("/{property_id}/images", response_model=PropertyImageResponse, status_code=status.HTTP_201_CREATED)
async def upload_property_image(
    property_id: str,
    file: UploadFile = File(...),
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    Upload an image for a property (staff/admin only).
    
    Args:
        property_id: Property UUID
        file: Image file to upload
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Created property image object
        
    Raises:
        HTTPException: 404 if property not found
    """
    property_obj = db.query(Property).filter(Property.id == property_id).first()
    
    if not property_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Property not found"
        )
    
    # Upload file to S3
    image_url = storage_service.upload_file(file, folder="properties")
    
    # Get next display order
    max_order = db.query(PropertyImage).filter(
        PropertyImage.property_id == property_id
    ).count()
    
    # Create image record
    new_image = PropertyImage(
        property_id=property_id,
        image_url=image_url,
        display_order=max_order
    )
    
    db.add(new_image)
    db.commit()
    db.refresh(new_image)
    
    return new_image


@router.delete("/{property_id}/images/{image_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_property_image(
    property_id: str,
    image_id: str,
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    Delete a property image (staff/admin only).
    
    Args:
        property_id: Property UUID
        image_id: Image UUID
        current_user: Current authenticated user
        db: Database session
        
    Raises:
        HTTPException: 404 if image not found
    """
    image = db.query(PropertyImage).filter(
        PropertyImage.id == image_id,
        PropertyImage.property_id == property_id
    ).first()
    
    if not image:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found"
        )
    
    # Delete from storage
    storage_service.delete_file(image.image_url)
    
    # Delete from database
    db.delete(image)
    db.commit()
    
    return None

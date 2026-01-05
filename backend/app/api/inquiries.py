from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import Optional
from math import ceil
from app.database import get_db
from app.schemas.inquiry import InquiryCreate, InquiryUpdate, InquiryResponse, InquiryListResponse
from app.models.inquiry import Inquiry, InquiryStatus
from app.models.user import User
from app.api.deps import get_current_user, require_staff_or_admin

router = APIRouter(prefix="/inquiries", tags=["Inquiries"])


@router.post("", response_model=InquiryResponse, status_code=status.HTTP_201_CREATED)
def create_inquiry(inquiry_data: InquiryCreate, db: Session = Depends(get_db)):
    """
    Submit a new inquiry (public endpoint).
    
    Args:
        inquiry_data: Inquiry creation data
        db: Database session
        
    Returns:
        Created inquiry object
    """
    new_inquiry = Inquiry(**inquiry_data.model_dump())
    
    db.add(new_inquiry)
    db.commit()
    db.refresh(new_inquiry)
    
    return new_inquiry


@router.get("", response_model=InquiryListResponse)
def list_inquiries(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    status_filter: Optional[InquiryStatus] = None,
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    List all inquiries with filtering and pagination (staff/admin only).
    
    Args:
        page: Page number (1-indexed)
        page_size: Number of items per page
        status_filter: Filter by inquiry status
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Paginated list of inquiries
    """
    query = db.query(Inquiry)
    
    # Apply filters
    if status_filter:
        query = query.filter(Inquiry.status == status_filter)
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    offset = (page - 1) * page_size
    inquiries = query.order_by(Inquiry.created_at.desc()).offset(offset).limit(page_size).all()
    
    return {
        "data": inquiries,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": ceil(total / page_size) if total > 0 else 0
    }


@router.get("/{inquiry_id}", response_model=InquiryResponse)
def get_inquiry(
    inquiry_id: str,
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    Get inquiry details by ID (staff/admin only).
    
    Args:
        inquiry_id: Inquiry UUID
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Inquiry object
        
    Raises:
        HTTPException: 404 if inquiry not found
    """
    inquiry = db.query(Inquiry).filter(Inquiry.id == inquiry_id).first()
    
    if not inquiry:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Inquiry not found"
        )
    
    return inquiry


@router.put("/{inquiry_id}", response_model=InquiryResponse)
def update_inquiry(
    inquiry_id: str,
    inquiry_data: InquiryUpdate,
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    Update inquiry status and notes (staff/admin only).
    
    Args:
        inquiry_id: Inquiry UUID
        inquiry_data: Inquiry update data
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Updated inquiry object
        
    Raises:
        HTTPException: 404 if inquiry not found
    """
    inquiry = db.query(Inquiry).filter(Inquiry.id == inquiry_id).first()
    
    if not inquiry:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Inquiry not found"
        )
    
    # Update fields
    update_data = inquiry_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(inquiry, field, value)
    
    db.commit()
    db.refresh(inquiry)
    
    return inquiry


@router.delete("/{inquiry_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_inquiry(
    inquiry_id: str,
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    Delete an inquiry (staff/admin only).
    
    Args:
        inquiry_id: Inquiry UUID
        current_user: Current authenticated user
        db: Database session
        
    Raises:
        HTTPException: 404 if inquiry not found
    """
    inquiry = db.query(Inquiry).filter(Inquiry.id == inquiry_id).first()
    
    if not inquiry:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Inquiry not found"
        )
    
    db.delete(inquiry)
    db.commit()
    
    return None

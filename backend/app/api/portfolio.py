from fastapi import APIRouter, Depends, HTTPException, status, Query, UploadFile, File
from sqlalchemy.orm import Session
from typing import Optional
from math import ceil
from app.database import get_db
from app.schemas.portfolio import (
    PortfolioProjectCreate, PortfolioProjectUpdate, 
    PortfolioProjectResponse, PortfolioListResponse, ProjectImageResponse
)
from app.models.portfolio import PortfolioProject, ProjectImage, ProjectCategory
from app.models.user import User
from app.api.deps import get_current_user, require_staff_or_admin
from app.core.storage import storage_service

router = APIRouter(prefix="/portfolio", tags=["Portfolio"])


@router.get("", response_model=PortfolioListResponse)
def list_portfolio_projects(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    category: Optional[ProjectCategory] = None,
    db: Session = Depends(get_db)
):
    """
    List all portfolio projects with filtering and pagination (public endpoint).
    
    Args:
        page: Page number (1-indexed)
        page_size: Number of items per page
        category: Filter by project category
        db: Database session
        
    Returns:
        Paginated list of portfolio projects
    """
    query = db.query(PortfolioProject)
    
    # Apply filters
    if category:
        query = query.filter(PortfolioProject.category == category)
    
    # Get total count
    total = query.count()
    
    # Apply pagination
    offset = (page - 1) * page_size
    projects = query.order_by(PortfolioProject.created_at.desc()).offset(offset).limit(page_size).all()
    
    return {
        "data": projects,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": ceil(total / page_size) if total > 0 else 0
    }


@router.get("/{project_id}", response_model=PortfolioProjectResponse)
def get_portfolio_project(project_id: str, db: Session = Depends(get_db)):
    """
    Get portfolio project details by ID (public endpoint).
    
    Args:
        project_id: Project UUID
        db: Database session
        
    Returns:
        Portfolio project object with images
        
    Raises:
        HTTPException: 404 if project not found
    """
    project = db.query(PortfolioProject).filter(PortfolioProject.id == project_id).first()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Portfolio project not found"
        )
    
    return project


@router.post("", response_model=PortfolioProjectResponse, status_code=status.HTTP_201_CREATED)
def create_portfolio_project(
    project_data: PortfolioProjectCreate,
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    Create a new portfolio project (staff/admin only).
    
    Args:
        project_data: Project creation data
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Created portfolio project object
    """
    new_project = PortfolioProject(
        **project_data.model_dump(),
        created_by=current_user.id
    )
    
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    
    return new_project


@router.put("/{project_id}", response_model=PortfolioProjectResponse)
def update_portfolio_project(
    project_id: str,
    project_data: PortfolioProjectUpdate,
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    Update portfolio project information (staff/admin only).
    
    Args:
        project_id: Project UUID
        project_data: Project update data
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Updated portfolio project object
        
    Raises:
        HTTPException: 404 if project not found
    """
    project = db.query(PortfolioProject).filter(PortfolioProject.id == project_id).first()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Portfolio project not found"
        )
    
    # Update fields
    update_data = project_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(project, field, value)
    
    db.commit()
    db.refresh(project)
    
    return project


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_portfolio_project(
    project_id: str,
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    Delete a portfolio project (staff/admin only).
    
    Args:
        project_id: Project UUID
        current_user: Current authenticated user
        db: Database session
        
    Raises:
        HTTPException: 404 if project not found
    """
    project = db.query(PortfolioProject).filter(PortfolioProject.id == project_id).first()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Portfolio project not found"
        )
    
    # Delete associated images from storage
    for image in project.images:
        storage_service.delete_file(image.image_url)
    
    db.delete(project)
    db.commit()
    
    return None


@router.post("/{project_id}/images", response_model=ProjectImageResponse, status_code=status.HTTP_201_CREATED)
async def upload_project_image(
    project_id: str,
    file: UploadFile = File(...),
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    Upload an image for a portfolio project (staff/admin only).
    
    Args:
        project_id: Project UUID
        file: Image file to upload
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Created project image object
        
    Raises:
        HTTPException: 404 if project not found
    """
    project = db.query(PortfolioProject).filter(PortfolioProject.id == project_id).first()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Portfolio project not found"
        )
    
    # Upload file to S3
    image_url = storage_service.upload_file(file, folder="portfolio")
    
    # Get next display order
    max_order = db.query(ProjectImage).filter(
        ProjectImage.project_id == project_id
    ).count()
    
    # Create image record
    new_image = ProjectImage(
        project_id=project_id,
        image_url=image_url,
        display_order=max_order
    )
    
    db.add(new_image)
    db.commit()
    db.refresh(new_image)
    
    return new_image


@router.delete("/{project_id}/images/{image_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project_image(
    project_id: str,
    image_id: str,
    current_user: User = Depends(require_staff_or_admin),
    db: Session = Depends(get_db)
):
    """
    Delete a project image (staff/admin only).
    
    Args:
        project_id: Project UUID
        image_id: Image UUID
        current_user: Current authenticated user
        db: Database session
        
    Raises:
        HTTPException: 404 if image not found
    """
    image = db.query(ProjectImage).filter(
        ProjectImage.id == image_id,
        ProjectImage.project_id == project_id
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

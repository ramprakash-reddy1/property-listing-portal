from typing import List
from fastapi import HTTPException, status
from app.models.user import UserRole


def check_permission(user_role: UserRole, allowed_roles: List[UserRole]) -> bool:
    """
    Check if user role has permission.
    
    Args:
        user_role: Current user's role
        allowed_roles: List of roles that are allowed
        
    Returns:
        True if user has permission, False otherwise
    """
    return user_role in allowed_roles


def require_permission(user_role: UserRole, allowed_roles: List[UserRole]) -> None:
    """
    Require user to have specific role, raise exception if not.
    
    Args:
        user_role: Current user's role
        allowed_roles: List of roles that are allowed
        
    Raises:
        HTTPException: 403 Forbidden if user doesn't have permission
    """
    if not check_permission(user_role, allowed_roles):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to perform this action"
        )


# Permission presets for common operations
ADMIN_ONLY = [UserRole.ADMIN]
STAFF_AND_ADMIN = [UserRole.ADMIN, UserRole.STAFF]
ALL_AUTHENTICATED = [UserRole.ADMIN, UserRole.STAFF, UserRole.USER]

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import User
from schemas import ProfileResponse, ProfileUpdateRequest, MessageResponse
from auth import get_current_user

router = APIRouter(prefix="/profile", tags=["Profile"])


@router.get("/me", response_model=ProfileResponse)
def get_profile(current_user: User = Depends(get_current_user)):
    """
    Get current user's profile
    
    Requires valid JWT token in Authorization header
    Returns user profile including id, name, email, and bio
    """
    return ProfileResponse(
        id=current_user.id,
        name=current_user.name,
        email=current_user.email,
        bio=current_user.bio
    )


@router.put("/me", response_model=MessageResponse)
def update_profile(
    request: ProfileUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Update current user's profile
    
    Requires valid JWT token in Authorization header
    Allows updating name and/or bio
    Returns success message
    """
    # Update fields if provided
    if request.name is not None:
        current_user.name = request.name
    
    if request.bio is not None:
        current_user.bio = request.bio
    
    db.commit()
    db.refresh(current_user)
    
    return MessageResponse(message="Profile updated")

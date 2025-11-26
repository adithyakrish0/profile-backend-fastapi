from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional


class SignupRequest(BaseModel):
    """Request schema for user signup"""
    name: str
    email: EmailStr
    password: str
    
    @field_validator('name')
    @classmethod
    def validate_name(cls, v):
        if not v or not v.strip():
            raise ValueError('Name cannot be empty')
        if len(v.strip()) < 2:
            raise ValueError('Name must be at least 2 characters long')
        return v.strip()
    
    @field_validator('password')
    @classmethod
    def validate_password(cls, v):
        if len(v) < 6:
            raise ValueError('Password must be at least 6 characters long')
        return v


class LoginRequest(BaseModel):
    """Request schema for user login"""
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    """Response schema for successful login"""
    token: str


class ProfileResponse(BaseModel):
    """Response schema for user profile"""
    id: int
    name: str
    email: str
    bio: Optional[str] = None
    
    class Config:
        from_attributes = True  # Enable ORM mode for SQLAlchemy models


class ProfileUpdateRequest(BaseModel):
    """Request schema for updating user profile"""
    name: Optional[str] = None
    bio: Optional[str] = None
    
    @field_validator('name')
    @classmethod
    def validate_name(cls, v):
        if v is not None:
            if not v.strip():
                raise ValueError('Name cannot be empty')
            if len(v.strip()) < 2:
                raise ValueError('Name must be at least 2 characters long')
            return v.strip()
        return v


class MessageResponse(BaseModel):
    """Generic message response schema"""
    message: str

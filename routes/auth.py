from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import User
from schemas import SignupRequest, LoginRequest, LoginResponse, MessageResponse
from auth import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/signup", response_model=MessageResponse, status_code=status.HTTP_201_CREATED)
def signup(request: SignupRequest, db: Session = Depends(get_db)):
    """
    Register a new user
    
    - Validates email format and password strength (handled by Pydantic schema)
    - Checks for duplicate email addresses
    - Hashes password securely with bcrypt
    - Creates new user record
    
    Returns success message on successful registration
    """
    try:
        print(f"[SIGNUP] Received request - Name: {request.name}, Email: {request.email}")
        
        # Check if email already exists
        existing_user = db.query(User).filter(User.email == request.email).first()
        if existing_user:
            print(f"[SIGNUP] Email already exists: {request.email}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        print(f"[SIGNUP] Hashing password...")
        # Hash the password
        password_hash = hash_password(request.password)
        print(f"[SIGNUP] Password hashed successfully")
        
        # Create new user
        print(f"[SIGNUP] Creating user record...")
        new_user = User(
            name=request.name,
            email=request.email,
            password_hash=password_hash,
            bio=None
        )
        
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        print(f"[SIGNUP] User created successfully - ID: {new_user.id}, Email: {new_user.email}")
        return MessageResponse(message="User created")
        
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except Exception as e:
        print(f"[SIGNUP ERROR] Unexpected error: {type(e).__name__}: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Signup failed: {str(e)}"
        )


@router.post("/login", response_model=LoginResponse)
def login(request: LoginRequest, db: Session = Depends(get_db)):
    """
    Authenticate user and return JWT token
    
    - Validates credentials
    - Verifies password hash
    - Generates JWT token with 1-hour expiry
    
    Returns JWT token for authenticated requests
    """
    try:
        print(f"[LOGIN] Received request - Email: {request.email}")
        
        # Find user by email
        user = db.query(User).filter(User.email == request.email).first()
        
        if not user:
            print(f"[LOGIN] User not found: {request.email}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        
        print(f"[LOGIN] User found - ID: {user.id}, verifying password...")
        # Verify password
        if not verify_password(request.password, user.password_hash):
            print(f"[LOGIN] Password verification failed for: {request.email}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        
        print(f"[LOGIN] Password verified, creating token...")
        # Create access token with user_id in payload
        access_token = create_access_token(data={"user_id": user.id})
        
        print(f"[LOGIN] Login successful for user: {user.email}")
        return LoginResponse(token=access_token)
        
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except Exception as e:
        print(f"[LOGIN ERROR] Unexpected error: {type(e).__name__}: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Login failed: {str(e)}"
        )


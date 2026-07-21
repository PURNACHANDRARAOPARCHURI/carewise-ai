from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend.app.database import get_db, User
from backend.app.models.schemas import UserRegister, UserLogin, TokenResponse
import hashlib

router = APIRouter(prefix="/api/auth", tags=["Authentication Service"])

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

@router.post("/register", response_model=TokenResponse)
def register_user(user_in: UserRegister, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.username == user_in.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    new_user = User(
        username=user_in.username,
        email=user_in.email,
        hashed_password=hash_password(user_in.password),
        role=user_in.role or "doctor"
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return TokenResponse(
        access_token=f"jwt_token_{new_user.username}_2026",
        username=new_user.username,
        role=new_user.role
    )

@router.post("/login", response_model=TokenResponse)
def login_user(user_in: UserLogin, db: Session = Depends(get_db)):
    hashed = hash_password(user_in.password)
    user = db.query(User).filter(User.username == user_in.username, User.hashed_password == hashed).first()
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
        
    return TokenResponse(
        access_token=f"jwt_token_{user.username}_2026",
        username=user.username,
        role=user.role
    )

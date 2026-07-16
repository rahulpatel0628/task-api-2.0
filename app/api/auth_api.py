from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.user import UserCreate, UserLogin, UserResponse, Token
from app.services.auth_service import AuthService

def get_db():
    db = SessionLocal()
    try: 
        yield db 
    finally:
        db.close()

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register",response_model=UserResponse,status_code=201)
def register(user: UserCreate,db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.register(user)


@router.post("/login",response_model=Token)
def login(user: UserLogin,db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.login(user)
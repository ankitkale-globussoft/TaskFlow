from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.dependencies.auth import get_current_user
from app.dependencies.admin_only import get_current_admin

from fastapi.security import OAuth2PasswordRequestForm

from app.core.database import get_db
from app.schema.auth import UserRegister, UserLogin, TokenResponse
from app.services.auth_service import (
    register_user,
    authenticate_user,
    generate_token
)

router = APIRouter(prefix='/auth', tags=["Auth"])

@router.get("/test")
def test(user=Depends(get_current_admin)):
    return { "id": user.id, "email": user.email }

@router.post("/register", status_code=201)
async def register(data: UserRegister, db: AsyncSession = Depends(get_db)):
    user = await register_user(db, data)
    return {"message": "User register successfully", "id": user.id}

@router.post("/login", response_model=TokenResponse)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)):

    user = await authenticate_user(db, form_data.username, form_data.password)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Email or Password",
        )
    
    token = generate_token(user)
    return {"access_token": token}
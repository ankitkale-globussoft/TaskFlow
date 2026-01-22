from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User
from app.core.sequrity import hash_passowrd, veryfy_password, create_access_token

async def register_user(db: AsyncSession, data):
    user = User(
        name= data.name,
        email= data.email,
        password= hash_passowrd(data.password),
    )

    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

async def authenticate_user(db: AsyncSession, email: str, password: str):
    result = await db.execute(select(User).where(User.email == email))
    user = result.scalar_one_or_none()
    print("--- this is user ---")
    print(user)
    if not user:
        return None
    if not veryfy_password(password, user.password):
        return None
    
    return user

def generate_token(user: User):
    return create_access_token({"sub": str(user.id)})
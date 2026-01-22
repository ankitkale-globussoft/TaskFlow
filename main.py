from fastapi import FastAPI, Depends
from app.router.auth import router as auth_router
from app.dependencies.auth import get_current_user

app = FastAPI()

@app.get('/')
async def root(user = Depends(get_current_user)):
    return {"id": user.id, "email": user.email}

app.include_router(auth_router)
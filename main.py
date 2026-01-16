from fastapi import FastAPI
from app.core.database import engine

app = FastAPI()

@app.get('/')
async def root():
    return {"msg": "TaskFlow api is Running"}
from contextlib import asynccontextmanager
from fastapi import FastAPI

from database import create_db_and_tables
import models

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/")
def home():
    return {"message": "Paisley Christmas Market API is running"}
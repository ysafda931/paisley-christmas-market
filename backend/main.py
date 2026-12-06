from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from database import create_db_and_tables, get_session
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session, select

from models import TraderApplication, TraderApplicationCreate, StatusUpdate, Admin
from auth import verify_password, create_token, get_current_admin


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "https://paisley-christmas-market-site.onrender.com"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Paisley Christmas Market API is running"}

@app.post("/applications", response_model=TraderApplication)
def create_application(
    application: TraderApplicationCreate,
    session: Session = Depends(get_session),
):
    if not application.consent:
        raise HTTPException(status_code=400, detail="Consent is required to process your application")

    db_application = TraderApplication.model_validate(application)
    session.add(db_application)
    session.commit()
    session.refresh(db_application)
    return db_application

@app.get("/applications", response_model=list[TraderApplication])
def list_applications(
    session: Session = Depends(get_session),
    admin: str = Depends(get_current_admin)
):
    return session.exec(select(TraderApplication)).all()

@app.get("/applications/{application_id}", response_model=TraderApplication)
def get_application(application_id: int,
                    
    session: Session = Depends(get_session),
    admin: str = Depends(get_current_admin)  
):
    application = session.get(TraderApplication, application_id)
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    return application

@app.patch("/applications/{application_id}/status", response_model=TraderApplication)
def update_status(
    application_id: int,
    update: StatusUpdate,
    session: Session = Depends(get_session),
    admin: str = Depends(get_current_admin)
):
    application = session.get(TraderApplication, application_id)
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")

    application.status = update.status
    session.add(application)
    session.commit()
    session.refresh(application)
    return application

@app.post("/login")
def login(
    form: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session),
):
    admin = session.exec(select(Admin).where(Admin.email == form.username)).first()
    if not admin or not verify_password(form.password, admin.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    return {"access_token": create_token(admin.email), "token_type": "bearer"}
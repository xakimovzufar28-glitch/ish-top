from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from sqlalchemy import text

from app.database import Base, engine
from app.models.user import User
from app.models.company import Company
from app.models.vacancy import Vacancy
from app.models.application import Application
from app.api.auth import router as auth_router


app = FastAPI(
    title="ISH TOP API",
    version="1.0.0"
)

# Ma'lumotlar bazasi jadvallarini yaratish
Base.metadata.create_all(bind=engine)

# Autentifikatsiya API
app.include_router(auth_router)

# Frontend manzili
FRONTEND_FILE = (
    Path(__file__).resolve().parents[2]
    / "frontend"
    / "index.html"
)


@app.get("/", include_in_schema=False)
def homepage():
    return FileResponse(FRONTEND_FILE)


@app.get("/health/database")
def database_health():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {
        "database": "connected",
        "status": "success"
    }

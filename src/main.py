# src/main.py
import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.v1.endpoints.auth import router as auth_router
from src.api.v1.endpoints.students import router as students_router
from src.api.v1.endpoints.attendance import router as attendance_router
from src.api.v1.endpoints.chat import router as chat_router
from src.api.v1.endpoints.courses import router as courses_router
from src.api.v1.endpoints.google_auth import router as google_router
from src.api.v1.endpoints.student_portal import router as student_portal_router
from src.api.v1.endpoints.organizations import router as organizations_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    from src.ai.recognition_pipeline import RecognitionPipeline
    print("Loading AI models...")
    app.state.pipeline = RecognitionPipeline()
    print("AI models loaded. Ready.")
    yield


app = FastAPI(
    title="AI-Powered Smart Attendance System",
    version="1.0.0",
    lifespan=lifespan,
)

# Build CORS origins from env var (comma-separated) + defaults
_default_origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://attendance_ui:3000",
]
_env_origins = [
    o.strip() for o in os.getenv("CORS_ORIGINS", "").split(",") if o.strip()
]
_all_origins = list(set(_default_origins + _env_origins))

app.add_middleware(
    CORSMiddleware,
    allow_origins=_all_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router,       prefix="/api/v1")
app.include_router(google_router,     prefix="/api/v1")
app.include_router(students_router,   prefix="/api/v1")
app.include_router(attendance_router, prefix="/api/v1")
app.include_router(chat_router,       prefix="/api/v1")
app.include_router(courses_router,    prefix="/api/v1")
app.include_router(student_portal_router, prefix="/api/v1")
app.include_router(organizations_router, prefix="/api/v1")


@app.get("/")
def root():
    return {"message": "AI-Powered Smart Attendance System", "docs": "/docs"}
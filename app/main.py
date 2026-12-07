from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import app.db.models as db_models  # noqa: F401
from app.api.computer import router as computer_router
from app.api.feedback import router as feedback_router
from app.api.opening_name import router as opening_name_router
from app.api.pgn import router as pgn_router
from app.config import settings
from app.db.base import Base
from app.db.session import engine

app = FastAPI(
    title="Chess Opening Trainer API",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.authorized_frontends,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Accept", "Authorization"],
)

app.include_router(computer_router)
app.include_router(feedback_router)
app.include_router(opening_name_router)
app.include_router(pgn_router)

Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "Chess Opening Trainer API."}


@app.get("/health")
def health_check():
    return {"status": "healthy"}

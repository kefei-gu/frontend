"""
Hydroponic Analytics Platform - FastAPI Backend
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import auth, menu, user, hydroponic

app = FastAPI(title="Hydroponic Analytics API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(user.router, prefix="/api/user", tags=["user"])
app.include_router(menu.router, prefix="/api/menu", tags=["menu"])
app.include_router(hydroponic.router, prefix="/api/hydroponic", tags=["hydroponic"])

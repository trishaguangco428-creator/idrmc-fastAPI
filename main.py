from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from core.config import settings
from routers import (
    flood, auth, users, incidents,
    alerts, evacuation, residents,
    resources, activity_log, dashboard,
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("🚀 IDRMS FastAPI running on port 8001")
    print(f"📡 Django backup URL: {settings.DJANGO_API_URL}")
    yield
    print("🛑 Shutting down")

app = FastAPI(
    title="IDRMS FastAPI — AI + Backup Backend",
    description="Flood Risk Prediction AI + Full Backup Backend — Barangay Kauswagan, CDO",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# AI
app.include_router(flood.router)

# Backup Backend
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(incidents.router)
app.include_router(alerts.router)
app.include_router(evacuation.router)
app.include_router(residents.router)
app.include_router(resources.router)
app.include_router(activity_log.router)
app.include_router(dashboard.router)

@app.get("/", tags=["Health"])
def root():
    return {"service": "IDRMS FastAPI", "status": "running"}

@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}
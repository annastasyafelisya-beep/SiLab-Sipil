# SiLab Sipil

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

# Import routers
from backend.routers import calc_asphalt, calc_structures, calc_soil, calc_hydraulics, calc_surveying

app = FastAPI(
    title="SiLab Sipil API",
    description="Backend API for Civil Engineering Laboratory Calculators",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(calc_asphalt.router, prefix="/api/calculator/asphalt", tags=["Jalan dan Aspal"])
app.include_router(calc_structures.router, prefix="/api/calculator/structures", tags=["Struktur dan Bahan"])
app.include_router(calc_soil.router, prefix="/api/calculator/soil", tags=["Mekanika Tanah"])
app.include_router(calc_hydraulics.router, prefix="/api/calculator/hydraulics", tags=["Hidrolika"])
app.include_router(calc_surveying.router, prefix="/api/calculator/surveying", tags=["Ilmu Ukur Tanah"])

# Serve static frontend files
app.mount("/", StaticFiles(directory=".", html=True), name="frontend")

@app.on_event("startup")
async def startup():
    print("✅ SiLab Sipil API is running!")
    print(f"📁 Serving static files from: {os.getcwd()}")

@app.get("/api/health")
def health_check():
    return {"status": "OK", "app": "SiLab Sipil"}

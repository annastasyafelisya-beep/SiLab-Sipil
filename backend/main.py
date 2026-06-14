from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routers (will be created next)
from backend.routers import calc_asphalt, calc_structures, calc_soil, calc_hydraulics, calc_surveying

app = FastAPI(
    title="SiLab Sipil API",
    description="Backend API for Civil Engineering Laboratory Calculators",
    version="1.0.0"
)

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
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

from backend.routers import drive_api
app.include_router(drive_api.router, prefix="/api/drive", tags=["Google Drive Integration"])

@app.get("/")
def read_root():
    return {"message": "Welcome to SiLab Sipil API. Access /docs for API documentation."}

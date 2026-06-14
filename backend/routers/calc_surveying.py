from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any

router = APIRouter()

class PolygonInput(BaseModel):
    jumlah_titik: int
    jarak_total: float # m
    sudut_derajat: int
    sudut_menit: int
    sudut_detik: float

class PolygonOutput(BaseModel):
    syarat_sudut: float # derajat
    total_sudut_terukur: float # derajat
    kesalahan_sudut: float # detik
    toleransi: float # detik
    status: str
    chart_data: Dict[str, Any]

@router.post("/polygon", response_model=PolygonOutput)
def calculate_polygon(data: PolygonInput):
    # Syarat Geometris Sudut Dalam = (n - 2) * 180
    syarat_sudut = (data.jumlah_titik - 2) * 180.0
    
    # Total Sudut Terukur (Konversi ke Derajat Desimal)
    total_sudut_terukur = data.sudut_derajat + (data.sudut_menit / 60.0) + (data.sudut_detik / 3600.0)
    
    # Kesalahan Penutup Sudut (dalam detik)
    kesalahan_derajat = total_sudut_terukur - syarat_sudut
    kesalahan_detik = kesalahan_derajat * 3600.0
    
    # Toleransi Kesalahan (misal untuk pengukuran theodolite biasa: 10 detik * akar(n))
    import math
    toleransi = 10 * math.sqrt(data.jumlah_titik)
    
    status = "Masuk Toleransi" if abs(kesalahan_detik) <= toleransi else "Di Luar Toleransi (Ukur Ulang)"
    
    # Visualisasi Sketsa Poligon Sederhana (Reguler polygon as mock)
    angles = [2 * math.pi * i / data.jumlah_titik for i in range(data.jumlah_titik)]
    # Menutup poligon
    angles.append(angles[0])
    
    radius = data.jarak_total / (2 * math.pi) # Mock radius
    x_coords = [radius * math.cos(a) for a in angles]
    y_coords = [radius * math.sin(a) for a in angles]
    
    chart_data = {
        "type": "scatter",
        "data": {
            "datasets": [{
                "label": "Sketsa Titik Poligon",
                "data": [{"x": round(x, 2), "y": round(y, 2)} for x, y in zip(x_coords, y_coords)],
                "borderColor": "green",
                "backgroundColor": "rgba(0,255,0,0.5)",
                "showLine": True,
                "tension": 0,
                "fill": True
            }]
        },
        "options": {
            "responsive": True,
            "maintainAspectRatio": True, # Keep it square for shape
            "plugins": {
                "title": { "display": True, "text": f"Sketsa Poligon Tertutup ({data.jumlah_titik} Titik)" }
            }
        }
    }
    
    return PolygonOutput(
        syarat_sudut=round(syarat_sudut, 4),
        total_sudut_terukur=round(total_sudut_terukur, 4),
        kesalahan_sudut=round(kesalahan_detik, 2),
        toleransi=round(toleransi, 2),
        status=status,
        chart_data=chart_data
    )

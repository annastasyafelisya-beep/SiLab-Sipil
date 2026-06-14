from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any

router = APIRouter()

class DCPInput(BaseModel):
    tumbukan_awal: int
    tumbukan_akhir: int
    kedalaman_penetrasi: float # mm

class DCPOutput(BaseModel):
    dcp_index: float # mm/tumbukan
    estimasi_cbr: float # %
    status: str
    chart_data: Dict[str, Any]

@router.post("/dcp", response_model=DCPOutput)
def calculate_dcp(data: DCPInput):
    selisih_tumbukan = data.tumbukan_akhir - data.tumbukan_awal
    
    # DCP Index (mm/tumbukan)
    dcp_index = data.kedalaman_penetrasi / selisih_tumbukan if selisih_tumbukan > 0 else 0
    
    # Rumus empiris USACE: Log(CBR) = 2.465 - 1.12 * Log(DCP)
    import math
    if dcp_index > 0:
        log_cbr = 2.465 - 1.12 * math.log10(dcp_index)
        estimasi_cbr = 10 ** log_cbr
    else:
        estimasi_cbr = 0
        
    status = "Subgrade Baik" if estimasi_cbr >= 6 else "Subgrade Buruk (Perlu Perkuatan)"
    
    # Visualisasi sederhana penetrasi vs tumbukan (Linear interpolation for chart)
    chart_data = {
        "type": "line",
        "data": {
            "labels": [data.tumbukan_awal, data.tumbukan_akhir],
            "datasets": [{
                "label": "Kedalaman Penetrasi (mm)",
                "data": [0, -data.kedalaman_penetrasi], # Negatif agar grafik turun ke bawah menembus tanah
                "borderColor": "rgb(139, 69, 19)", # Coklat tanah
                "backgroundColor": "rgba(139, 69, 19, 0.2)",
                "fill": True,
                "tension": 0
            }]
        },
        "options": {
            "responsive": True,
            "maintainAspectRatio": False,
            "scales": { 
                "y": { "title": {"display": True, "text": "Kedalaman (mm)"} },
                "x": { "title": {"display": True, "text": "Jumlah Tumbukan"} }
            },
            "plugins": {
                "title": { "display": True, "text": "Visualisasi Penetrasi Konus (DCP)" }
            }
        }
    }
    
    return DCPOutput(
        dcp_index=round(dcp_index, 2),
        estimasi_cbr=round(estimasi_cbr, 2),
        status=status,
        chart_data=chart_data
    )

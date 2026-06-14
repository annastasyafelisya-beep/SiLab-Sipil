from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any
import math

router = APIRouter()

class KuatTekanInput(BaseModel):
    diameter: float  # mm
    tinggi: float    # mm
    berat: float     # kg
    beban_hancur: float # kN
    umur_hari: int   # hari

class KuatTekanOutput(BaseModel):
    berat_jenis: float
    luas_penampang: float
    kuat_tekan_aktual: float # MPa
    faktor_koreksi: float
    kuat_tekan_28_hari: float # MPa
    status: str
    chart_data: Dict[str, Any]

@router.post("/kuat-tekan", response_model=KuatTekanOutput)
def calculate_kuat_tekan(data: KuatTekanInput):
    # Luas penampang silinder (mm2)
    luas_penampang = (math.pi / 4) * (data.diameter ** 2)
    
    # Volume silinder (m3)
    volume_m3 = luas_penampang * data.tinggi / 1e9
    
    # Berat Jenis (kg/m3)
    berat_jenis = data.berat / volume_m3 if volume_m3 > 0 else 0
    
    # Kuat tekan aktual (MPa = N/mm2) -> kN to N (* 1000)
    kuat_tekan_aktual = (data.beban_hancur * 1000) / luas_penampang if luas_penampang > 0 else 0
    
    # Faktor koreksi umur beton (PBI 1971 / SNI)
    umur_faktor = {3: 0.46, 7: 0.65, 14: 0.88, 21: 0.95, 28: 1.00}
    faktor = umur_faktor.get(data.umur_hari, 1.0)
    
    # Estimasi 28 hari
    kuat_tekan_28_hari = kuat_tekan_aktual / faktor if faktor > 0 else 0
    
    # Asumsi Mutu Target = 20 MPa
    target = 20.0
    status = "OK (Lulus Mutu)" if kuat_tekan_28_hari >= target else "Periksa Mutu (Gagal)"
    
    # Proyeksi kekuatan beton dari hari ke-3 sampai 28
    hari_plot = [3, 7, 14, 21, 28]
    kekuatan_plot = [kuat_tekan_28_hari * umur_faktor[h] for h in hari_plot]
    
    chart_data = {
        "type": "line",
        "data": {
            "labels": [f"Hari ke-{h}" for h in hari_plot],
            "datasets": [
                {
                    "label": "Proyeksi Kuat Tekan (MPa)",
                    "data": [round(val, 2) for val in kekuatan_plot],
                    "borderColor": "rgb(54, 162, 235)",
                    "tension": 0.3,
                    "fill": False
                },
                {
                    "label": "Kuat Tekan Aktual",
                    "data": [round(kuat_tekan_aktual, 2) if h == data.umur_hari else None for h in hari_plot],
                    "backgroundColor": "rgb(255, 99, 132)",
                    "pointRadius": 8,
                    "type": "scatter"
                }
            ]
        },
        "options": {
            "responsive": True,
            "maintainAspectRatio": False,
            "scales": { "y": { "beginAtZero": True, "title": {"display": True, "text": "Kuat Tekan (MPa)"} } },
            "plugins": {
                "title": { "display": True, "text": "Kurva Perkembangan Kuat Tekan Beton" }
            }
        }
    }
    
    return KuatTekanOutput(
        berat_jenis=round(berat_jenis, 2),
        luas_penampang=round(luas_penampang, 2),
        kuat_tekan_aktual=round(kuat_tekan_aktual, 2),
        faktor_koreksi=faktor,
        kuat_tekan_28_hari=round(kuat_tekan_28_hari, 2),
        status=status,
        chart_data=chart_data
    )

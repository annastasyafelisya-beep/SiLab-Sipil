from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any

router = APIRouter()

class FlumeInput(BaseModel):
    lebar_saluran: float # m
    kedalaman_air: float # m
    jarak_pelampung: float # m
    waktu: float # detik

class FlumeOutput(BaseModel):
    luas_penampang: float # m2
    keliling_basah: float # m
    jari_jari_hidrolis: float # m
    kecepatan_aliran: float # m/s
    debit_aliran: float # m3/s
    status: str
    chart_data: Dict[str, Any]

@router.post("/flume-test", response_model=FlumeOutput)
def calculate_flume(data: FlumeInput):
    # Luas Penampang Basah (m2) untuk saluran persegi
    luas_penampang = data.lebar_saluran * data.kedalaman_air
    
    # Keliling Basah (m)
    keliling_basah = data.lebar_saluran + (2 * data.kedalaman_air)
    
    # Jari-jari Hidrolis (m)
    jari_jari_hidrolis = luas_penampang / keliling_basah if keliling_basah > 0 else 0
    
    # Kecepatan Aliran Pelampung (m/s)
    kecepatan_permukaan = data.jarak_pelampung / data.waktu if data.waktu > 0 else 0
    # Faktor koreksi pelampung permukaan untuk kecepatan rata-rata (misal 0.85)
    kecepatan_aliran = kecepatan_permukaan * 0.85
    
    # Debit Aliran (m3/s)
    debit_aliran = luas_penampang * kecepatan_aliran
    
    status = "Berhasil" if debit_aliran > 0 else "Data Tidak Valid"
    
    # Visualisasi Penampang Melintang Saluran
    chart_data = {
        "type": "line",
        "data": {
            "labels": ["-0.5", "0", str(data.lebar_saluran), str(data.lebar_saluran + 0.5)],
            "datasets": [
                {
                    "label": "Muka Air",
                    "data": [data.kedalaman_air, data.kedalaman_air, data.kedalaman_air, data.kedalaman_air],
                    "borderColor": "blue",
                    "borderDash": [5, 5],
                    "fill": False,
                    "tension": 0
                },
                {
                    "label": "Dasar & Dinding Saluran",
                    "data": [data.kedalaman_air + 0.5, 0, 0, data.kedalaman_air + 0.5],
                    "borderColor": "gray",
                    "backgroundColor": "rgba(0,0,255,0.1)",
                    "fill": "-1", # Fill to previous dataset
                    "tension": 0
                }
            ]
        },
        "options": {
            "responsive": True,
            "maintainAspectRatio": False,
            "scales": { 
                "y": { "title": {"display": True, "text": "Elevasi (m)"} },
                "x": { "title": {"display": True, "text": "Lebar (m)"} }
            },
            "plugins": {
                "title": { "display": True, "text": "Penampang Melintang Saluran Terbuka" }
            }
        }
    }
    
    return FlumeOutput(
        luas_penampang=round(luas_penampang, 3),
        keliling_basah=round(keliling_basah, 3),
        jari_jari_hidrolis=round(jari_jari_hidrolis, 3),
        kecepatan_aliran=round(kecepatan_aliran, 3),
        debit_aliran=round(debit_aliran, 4),
        status=status,
        chart_data=chart_data
    )

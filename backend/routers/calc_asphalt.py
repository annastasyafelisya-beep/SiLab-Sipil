from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any

router = APIRouter()

class MarshallInput(BaseModel):
    kadar_aspal: float # %
    berat_udara: float # g
    berat_ssd: float # g
    berat_air: float # g
    beban_maksimum: float # kg (Dial Reading)
    flow: float # mm

class MarshallOutput(BaseModel):
    kepadatan: float
    vim: float
    vma: float
    vfb: float
    stabilitas: float
    mq: float # Marshall Quotient
    status: str
    chart_data: Dict[str, Any]

@router.post("/marshall", response_model=MarshallOutput)
def calculate_marshall(data: MarshallInput):
    # Validasi basic agar tidak bagi nol
    volume_benda_uji = data.berat_ssd - data.berat_air
    if volume_benda_uji <= 0:
        volume_benda_uji = 1
        
    # Kepadatan (Bulk Specific Gravity)
    kepadatan = data.berat_udara / volume_benda_uji
    
    # Mock perhitungan Volumetrik berdasarkan empirical
    # Asumsi berat jenis efektif agregat 2.65, bj aspal 1.03
    bj_max_campuran = 100 / ((100 - data.kadar_aspal)/2.65 + data.kadar_aspal/1.03)
    
    vim = (1 - (kepadatan / bj_max_campuran)) * 100
    vma = 100 - ((kepadatan * (100 - data.kadar_aspal)) / 2.65)
    vfb = (100 * (vma - vim)) / vma if vma > 0 else 0
    
    # Stabilitas (misal faktor kalibrasi proving ring = 1.2 kg -> N = *9.81, convert to kN / 1000)
    # Kita jadikan satuan kg saja
    stabilitas = data.beban_maksimum * 1.2 
    
    mq = stabilitas / data.flow if data.flow > 0 else 0
    
    # Cek Spesifikasi Bina Marga (misal AC-WC)
    # Stabilitas min 800 kg, Flow 2-4 mm, VIM 3-5%
    if stabilitas >= 800 and 2 <= data.flow <= 4 and 3 <= vim <= 5:
        status = "Memenuhi Spesifikasi"
    else:
        status = "Tidak Memenuhi"
        
    # Chart Data: Bar Chart Stabilitas vs Batas Minimum
    chart_data = {
        "type": "bar",
        "data": {
            "labels": ["Stabilitas Aktual", "Batas Minimum (800)"],
            "datasets": [{
                "label": "Stabilitas (kg)",
                "data": [round(stabilitas, 2), 800],
                "backgroundColor": ["rgba(255, 99, 132, 0.8)" if stabilitas < 800 else "rgba(75, 192, 192, 0.8)", "rgba(201, 203, 207, 0.5)"],
                "borderColor": ["rgb(255, 99, 132)" if stabilitas < 800 else "rgb(75, 192, 192)", "rgb(201, 203, 207)"],
                "borderWidth": 1
            }]
        },
        "options": {
            "responsive": True,
            "maintainAspectRatio": False,
            "scales": { "y": { "beginAtZero": True } },
            "plugins": {
                "title": { "display": True, "text": f"Analisis Stabilitas Marshall (Kadar Aspal {data.kadar_aspal}%)" }
            }
        }
    }
    
    return MarshallOutput(
        kepadatan=round(kepadatan, 3),
        vim=round(vim, 2),
        vma=round(vma, 2),
        vfb=round(vfb, 2),
        stabilitas=round(stabilitas, 2),
        mq=round(mq, 2),
        status=status,
        chart_data=chart_data
    )

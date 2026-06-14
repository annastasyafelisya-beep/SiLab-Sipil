from fastapi import APIRouter
from pydantic import BaseModel
import sys
import os

# Add parent directory to path so we can import services
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from services.google_drive import fetch_files_from_drive

router = APIRouter()

@router.get("/modules")
def get_modules(folder_id: str = None):
    """
    Endpoint to retrieve the list of lab modules from Google Drive.
    """
    result = fetch_files_from_drive(folder_keyword='modul', folder_id=folder_id)
    return result

@router.get("/standards")
def get_standards(folder_id: str = None):
    """
    Endpoint to retrieve the list of lab testing standards from Google Drive.
    """
    result = fetch_files_from_drive(folder_keyword='Standart Pengujian Lab', folder_id=folder_id)
    return result

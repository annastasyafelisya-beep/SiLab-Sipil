import os
import json

# Fallback/Mock data if credentials are not available
MOCK_MODULES = [
    {
        "id": "mock_file_1",
        "name": "Modul Praktikum - Struktur & Bahan.pdf",
        "size": "2.4 MB",
        "category": "Struktur & Bahan",
        "url": "#",
        "icon": "foundation"
    },
    {
        "id": "mock_file_2",
        "name": "Modul Praktikum - Jalan & Aspal.pdf",
        "size": "1.8 MB",
        "category": "Jalan & Aspal",
        "url": "#",
        "icon": "add_road"
    },
    {
        "id": "mock_file_3",
        "name": "Modul Praktikum - Mekanika Tanah.pdf",
        "size": "3.1 MB",
        "category": "Mekanika Tanah",
        "url": "#",
        "icon": "public"
    },
    {
        "id": "mock_file_4",
        "name": "Modul Praktikum - Ilmu Ukur Tanah.pdf",
        "size": "1.5 MB",
        "category": "Ilmu Ukur Tanah",
        "url": "#",
        "icon": "architecture"
    },
    {
        "id": "mock_file_5",
        "name": "Modul Praktikum - Hidrolika.pdf",
        "size": "4.2 MB",
        "category": "Hidrolika",
        "url": "#",
        "icon": "water_drop"
    }
]

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
# For Service Account
SERVICE_ACCOUNT_FILE = os.path.join(BASE_DIR, "credentials.json")
# For OAuth2 User Account
OAUTH_CLIENT_FILE = os.path.join(BASE_DIR, "client_secret.json")
OAUTH_TOKEN_FILE = os.path.join(BASE_DIR, "token.json")

def get_drive_service():
    """
    Authenticates using either Service Account OR OAuth2 Client ID.
    Returns a googleapiclient.discovery.Resource object for Drive v3.
    """
    try:
        from googleapiclient.discovery import build
        
        # 1. Try Service Account First
        if os.path.exists(SERVICE_ACCOUNT_FILE):
            from google.oauth2 import service_account
            SCOPES = ['https://www.googleapis.com/auth/drive.readonly']
            creds = service_account.Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
            return build('drive', 'v3', credentials=creds)
            
        # 2. Try OAuth2 User Account (if Service Account is blocked by organization)
        elif os.path.exists(OAUTH_CLIENT_FILE) or os.path.exists(OAUTH_TOKEN_FILE):
            from google.oauth2.credentials import Credentials
            from google_auth_oauthlib.flow import InstalledAppFlow
            from google.auth.transport.requests import Request
            
            SCOPES = ['https://www.googleapis.com/auth/drive.readonly']
            creds = None
            
            # The file token.json stores the user's access and refresh tokens.
            if os.path.exists(OAUTH_TOKEN_FILE):
                creds = Credentials.from_authorized_user_file(OAUTH_TOKEN_FILE, SCOPES)
                
            # If there are no (valid) credentials available, let the user log in.
            if not creds or not creds.valid:
                if creds and creds.expired and creds.refresh_token:
                    creds.refresh(Request())
                else:
                    flow = InstalledAppFlow.from_client_secrets_file(OAUTH_CLIENT_FILE, SCOPES)
                    # This will open a browser for the user to login
                    creds = flow.run_local_server(port=0)
                # Save the credentials for the next run
                with open(OAUTH_TOKEN_FILE, 'w') as token:
                    token.write(creds.to_json())
                    
            return build('drive', 'v3', credentials=creds)
            
        else:
            return None
            
    except Exception as e:
        print(f"Error authenticating with Google Drive: {e}")
        return None

def fetch_files_from_drive(folder_keyword="modul", folder_id=None):
    """
    Fetches the list of files from a specific folder. If credentials aren't set up,
    returns mock data so the frontend can still be developed.
    """
    service = get_drive_service()
    
    if service is None:
        # Return mock data
        return {"status": "mock", "data": MOCK_MODULES}
        
    try:
        # Jika folder_id tidak diberikan, kita coba cari folder berdasarkan keyword
        if not folder_id:
            folder_query = f"mimeType='application/vnd.google-apps.folder' and name contains '{folder_keyword}' and trashed = false"
            folder_results = service.files().list(q=folder_query, pageSize=1, fields="files(id, name)").execute()
            folders = folder_results.get('files', [])
            if folders:
                folder_id = folders[0]['id']
                print(f"Auto-detected folder: {folders[0]['name']} (ID: {folder_id})")
        
        # Ambil file PDF dari folder tersebut (jika ditemukan), jika tidak ambil semua PDF
        if folder_id:
            query = f"'{folder_id}' in parents and trashed = false and mimeType='application/pdf'"
        else:
            query = "trashed = false and mimeType='application/pdf'"
            
        items = []
        page_token = None
        
        while True:
            results = service.files().list(
                q=query,
                pageSize=1000, 
                fields="nextPageToken, files(id, name, size, webViewLink, thumbnailLink)",
                pageToken=page_token
            ).execute()
            
            items.extend(results.get('files', []))
            page_token = results.get('nextPageToken', None)
            if not page_token:
                break
        formatted_items = []
        for item in items:
            size_bytes = int(item.get('size', 0))
            size_mb = size_bytes / (1024 * 1024) if size_bytes > 0 else 0
            formatted_items.append({
                "id": item.get("id"),
                "name": item.get("name"),
                "size": f"{size_mb:.2f} MB" if size_mb > 0 else "Unknown",
                "category": "Google Drive File",
                "url": item.get("webViewLink", "#"),
                "thumbnail": item.get("thumbnailLink", None),
                "icon": "picture_as_pdf"
            })
            
        return {"status": "live", "data": formatted_items}
        
    except Exception as e:
        print(f"An error occurred: {e}")
        return {"status": "error", "message": str(e), "data": MOCK_MODULES}

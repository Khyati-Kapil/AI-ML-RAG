from googleapiclient.discovery import build
from google.oauth2 import service_account
import os
import requests

SCOPES = ['https://www.googleapis.com/auth/drive.readonly']
DOWNLOAD_DIR = "project/data"

def get_drive_service():
    creds = service_account.Credentials.from_service_account_file(
        "credentials.json", scopes=SCOPES
    )
    return build('drive', 'v3', credentials=creds)

def fetch_and_download_files():
    service = get_drive_service()

    results = service.files().list(
        pageSize=10,
        fields="files(id, name, mimeType)"
    ).execute()

    files = results.get('files', [])
    downloaded_files = []

    for file in files:
        file_id = file['id']
        file_name = file['name']

        request = service.files().get_media(fileId=file_id)
        file_path = os.path.join(DOWNLOAD_DIR, file_name)

        with open(file_path, "wb") as f:
            f.write(request.execute())

        downloaded_files.append(file_path)

    return downloaded_files
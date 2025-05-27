import firebase_admin
from firebase_admin import credentials, auth, storage
import streamlit as st
from pathlib import Path
from typing import List, Dict

def initialize_firebase():
    """Initialize Firebase Admin SDK."""
    if not firebase_admin._apps:
        cred = credentials.Certificate(
            st.secrets["FIREBASE_CREDENTIALS"]
        )
        firebase_admin.initialize_app(cred, {
            'storageBucket': st.secrets["FIREBASE_STORAGE_BUCKET"]
        })

def upload_file(file_path: str, filename: str, user_id: str) -> str:
    """Upload a file to Firebase Storage."""
    bucket = storage.bucket()
    blob = bucket.blob(f"users/{user_id}/{filename}")
    
    blob.upload_from_filename(file_path)
    return blob.public_url

def get_user_files(user_id: str) -> List[Dict[str, str]]:
    """Get list of files uploaded by a user."""
    bucket = storage.bucket()
    blobs = bucket.list_blobs(prefix=f"users/{user_id}/")
    
    return [
        {
            "name": blob.name.split("/")[-1],
            "url": blob.public_url
        }
        for blob in blobs
    ]
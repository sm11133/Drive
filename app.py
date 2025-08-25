import streamlit as st
import json
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseUpload
import io

st.set_page_config(page_title="Drive File Uploader", page_icon="📁")
st.title("📤 Google Drive File Uploader (Upload credentials.json + File)")

# Step 1: Upload credentials.json
uploaded_json = st.file_uploader("Upload your credentials.json", type="json")

if uploaded_json is not None:
    try:
        credentials_dict = json.load(uploaded_json)
        st.success("✅ credentials.json loaded successfully!")

        # Authenticate Service Account
        credentials = service_account.Credentials.from_service_account_info(
            credentials_dict,
            scopes=['https://www.googleapis.com/auth/drive.file']
        )
        drive_service = build('drive', 'v3', credentials=credentials)

        # Step 2: Upload file
        uploaded_file = st.file_uploader("Choose a file to upload", type=None)

        if uploaded_file is not None:
            st.info(f"Uploading: {uploaded_file.name} ...")

            # Target folder ID (आपकी Drive folder)
            FOLDER_ID = '1lVsJ3-CjtgKaAyBszmaDWEC6MaOVpZwV'

            # File metadata and media
            file_metadata = {'name': uploaded_file.name, 'parents': [FOLDER_ID]}
            media = MediaIoBaseUpload(io.BytesIO(uploaded_file.getvalue()), mimetype=uploaded_file.type)

            try:
                # Upload file to Google Drive
                file = drive_service.files().create(
                    body=file_metadata,
                    media_body=media,
                    fields='id'
                ).execute()
                st.success(f"✅ File uploaded successfully! File ID: {file.get('id')}")
            except Exception as e:
                st.error(f"❌ Upload failed: {e}")

    except Exception as e:
        st.error(f"❌ Failed to read credentials.json: {e}")
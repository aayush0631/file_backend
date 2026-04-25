from fastapi import APIRouter, UploadFile, File
import uuid
import os
from datetime import datetime

from app.schemas.dataset import FileUploadResponse

router = APIRouter()

UPLOAD_DIR = "uploads"

@router.post("/", response_model=FileUploadResponse)
async def upload_file(file: UploadFile = File(...)):
    # Generate unique file ID
    file_id = str(uuid.uuid4())
    # Create file path
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}_{file.filename}")
    # Save file
    with open(file_path, "wb") as buffer:
        content = await file.read()
        buffer.write(content)
    return FileUploadResponse(
        file_id=file_id,
        filename=file.filename,
        uploaded_at=datetime.utcnow(),
        message="File uploaded successfully"
    )
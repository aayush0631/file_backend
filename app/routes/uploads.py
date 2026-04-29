from fastapi import APIRouter, UploadFile, File, HTTPException
import uuid
from datetime import datetime, timedelta, timezone
from enum import Enum
from pathlib import Path

from app.schemas.dataset import FileUploadResponse

router = APIRouter()

# Proper path handling
BASE_DIR = Path(__file__).resolve().parent.parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

# Temporary in-memory DB
FILES_DB = []


class ModelDate(str, Enum):
    today = "today"
    yesterday = "yesterday"


# Upload file
@router.post("/", response_model=FileUploadResponse)
async def upload_file(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())

    # Handle possible None filename
    filename = file.filename or "unknown.csv"

    file_path = UPLOAD_DIR / f"{file_id}_{filename}"

    # Save file in chunks (scalable)
    with open(file_path, "wb") as buffer:
        while chunk := await file.read(1024):
            buffer.write(chunk)

    file_data = {
        "file_id": file_id,
        "filename": filename,
        "uploaded_at": datetime.now(timezone.utc),
        "path": str(file_path)
    }

    FILES_DB.append(file_data)

    return FileUploadResponse(
        file_id=file_id,
        filename=filename,
        uploaded_at=datetime.now(timezone.utc),
        message="File uploaded successfully"
    )


# Get all files
@router.get("/", response_model=list[FileUploadResponse])
async def get_all_files(limit:int = 10,skip:int = 0):
    return [
        FileUploadResponse(
            file_id=file["file_id"],
            filename=file["filename"],
            uploaded_at=file["uploaded_at"],
            message="File fetched"
        )
        for file in FILES_DB
    ]


# Filter by date (must come BEFORE /{file_id})
@router.get("/filter/date/{date_filter}", response_model=list[FileUploadResponse])
async def filter_by_date(date_filter: ModelDate,limit:int = 10):
    now = datetime.now(timezone.utc)
    filtered = []

    if date_filter == ModelDate.today:
        filtered = [
            f for f in FILES_DB
            if f["uploaded_at"].date() == now.date()
        ]

    elif date_filter == ModelDate.yesterday:
        yesterday = now.date() - timedelta(days=1)
        filtered = [
            f for f in FILES_DB
            if f["uploaded_at"].date() == yesterday
        ]

    return [
        FileUploadResponse(
            file_id=f["file_id"],
            filename=f["filename"],
            uploaded_at=f["uploaded_at"],
            message="Filtered file"
        )
        for f in filtered
    ]


# Get file by ID
@router.get("/{file_id}", response_model=FileUploadResponse)
async def get_file(file_id: str):
    for file in FILES_DB:
        if file["file_id"] == file_id:
            return FileUploadResponse(
                file_id=file["file_id"],
                filename=file["filename"],
                uploaded_at=file["uploaded_at"],
                message="File fetched successfully"
            )

    raise HTTPException(status_code=404, detail="File not found")
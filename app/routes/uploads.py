from fastapi import APIRouter, UploadFile, File, HTTPException, Path
from fastapi.responses import FileResponse
import uuid
from datetime import datetime, timedelta, timezone
from enum import Enum
from pathlib import Path as FilePath

from app.schemas.dataset import FileUploadResponse, DatasetInfo

router = APIRouter()

# ----------------------------
# File Storage Setup
# ----------------------------
BASE_DIR = FilePath(__file__).resolve().parent.parent.parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

# In-memory DB (use database in production)
FILES_DB = []


# ----------------------------
# Enum for Filtering
# ----------------------------
class ModelDate(str, Enum):
    today = "today"
    yesterday = "yesterday"


# ----------------------------
# Upload File Endpoint
# ----------------------------
@router.post("/", response_model=FileUploadResponse)
async def upload_file(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())
    filename = file.filename or "unknown.csv"

    file_path = UPLOAD_DIR / f"{file_id}_{filename}"

    # Save file in chunks (efficient for large files)
    with open(file_path, "wb") as buffer:
        while chunk := await file.read(1024 * 1024):  # 1MB chunks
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
        uploaded_at=file_data["uploaded_at"],
        message="File uploaded successfully"
    )


# ----------------------------
# Get All Files (Pagination)
# ----------------------------
@router.get("/", response_model=list[FileUploadResponse])
async def get_all_files(limit: int = 10, skip: int = 0):
    data = FILES_DB[skip: skip + limit]

    return [
        FileUploadResponse(
            file_id=f["file_id"],
            filename=f["filename"],
            uploaded_at=f["uploaded_at"],
            message="File fetched"
        )
        for f in data
    ]


# ----------------------------
# Filter Files by Date
# ----------------------------
@router.get("/filter/date/{date_filter}", response_model=list[FileUploadResponse])
async def filter_by_date(
    date_filter: ModelDate = Path(
        ...,
        description="Filter files by upload date",
        examples=["today", "yesterday"]
    ),
    limit: int = 10
):
    now = datetime.now(timezone.utc)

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
    else:
        filtered = []

    return [
        FileUploadResponse(
            file_id=f["file_id"],
            filename=f["filename"],
            uploaded_at=f["uploaded_at"],
            message="Filtered file"
        )
        for f in filtered[:limit]
    ]


# ----------------------------
# Get File by ID
# ----------------------------
@router.get("/{file_id}", response_model=FileUploadResponse)
async def get_file(file_id: str):
    for f in FILES_DB:
        if f["file_id"] == file_id:
            return FileUploadResponse(
                file_id=f["file_id"],
                filename=f["filename"],
                uploaded_at=f["uploaded_at"],
                message="File fetched successfully"
            )

    raise HTTPException(status_code=404, detail="File not found")


# ----------------------------
# Download File
# ----------------------------
@router.get("/download/{file_id}")
async def download_file(file_id: str):
    for f in FILES_DB:
        if f["file_id"] == file_id:
            return FileResponse(
                path=f["path"],
                filename=f["filename"],
                media_type="application/octet-stream"
            )

    raise HTTPException(status_code=404, detail="File not found")
from pydantic import BaseModel
from datetime import datetime


class FileUploadResponse(BaseModel):
    file_id: str
    filename: str
    uploaded_at: datetime
    message: str

    class Config:
        from_attributes = True


class DatasetInfo(BaseModel):
    file_id: str
    filename: str
    rows: int
    columns: int

    class Config:
        from_attributes = True
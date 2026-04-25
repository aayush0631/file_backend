from pydantic import BaseModel
from datetime import datetime

class FileUploadResponse(BaseModel):
    file_id: str
    filename: str
    upload_date: datetime
    message: str

class DatasetInfo(BaseModel):
    file_id: str
    filename: str
    rows: int
    columns: int
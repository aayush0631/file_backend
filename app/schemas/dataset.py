from pydantic import BaseModel
from datetime import datetime


class FileUploadResponse(BaseModel):
    file_id: str
    filename: str
    uploaded_at: datetime
    message: str

    #for front end developers to understand the response structure and for better documentation

    model_config = {
        "from_attributes": True,
        "json_schema_extra": {
            "examples": [
                {
                    "file_id": "c1a2b3d4-uuid-example",
                    "filename": "dataset.csv",
                    "uploaded_at": "2026-05-06T10:30:00Z",
                    "message": "File uploaded successfully"
                }
            ]
        }
    }


class DatasetInfo(BaseModel):
    file_id: str
    filename: str
    rows: int
    columns: int

    #for front end developers to understand the response structure and for better documentation

    model_config = {
        "from_attributes": True,
        "json_schema_extra": {
            "examples": [
                {
                    "file_id": "c1a2b3d4-uuid-example",
                    "filename": "dataset.csv",
                    "rows": 1000,
                    "columns": 12
                }
            ]
        }
    }
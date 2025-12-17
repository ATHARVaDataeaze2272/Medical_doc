from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DocumentUpload(BaseModel):
    patient_id: int
    document_type: str
    custom_filename: Optional[str] = None

class DocumentResponse(BaseModel):
    id: int
    original_filename: str
    document_type: str
    file_size: int
    uploaded_by_id: int
    patient_id: int
    created_at: datetime
    uploaded_by_name: str
    patient_name: str
    
    class Config:
        from_attributes = True

class DocumentListResponse(BaseModel):
    documents: list[DocumentResponse]
    total: int
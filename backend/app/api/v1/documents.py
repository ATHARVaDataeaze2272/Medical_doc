from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from typing import Optional
import io
from app.database import get_db
from app.schemas.document import DocumentResponse, DocumentListResponse
from app.services.document_service import document_service
from app.api.deps import get_current_user, get_current_doctor
from app.models.user import User

router = APIRouter()

@router.post("/upload", response_model=DocumentResponse)
async def upload_document(
    file: UploadFile = File(...),
    patient_id: int = Form(...),
    document_type: str = Form(...),
    custom_filename: Optional[str] = Form(None),
    current_user: User = Depends(get_current_doctor),
    db: Session = Depends(get_db)
):
    file_content = await file.read()
    
    filename = custom_filename if custom_filename else file.filename
    
    document = document_service.create_document(
        db=db,
        file_content=file_content,
        original_filename=filename,
        document_type=document_type,
        file_size=len(file_content),
        mime_type=file.content_type,
        uploaded_by_id=current_user.id,
        patient_id=patient_id
    )
    
    return {
        **document.__dict__,
        "uploaded_by_name": f"{document.uploaded_by.first_name} {document.uploaded_by.last_name}",
        "patient_name": f"{document.patient.first_name} {document.patient.last_name}"
    }

@router.get("/list")
def list_documents(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    documents = document_service.get_documents(
        db, current_user.id, current_user.is_doctor
    )

    response = [
        {
            "id": doc.id,
            "original_filename": doc.original_filename,
            "uploaded_by_name": f"{doc.uploaded_by.first_name} {doc.uploaded_by.last_name}",
            "patient_name": f"{doc.patient.first_name} {doc.patient.last_name}",
            "created_at": doc.created_at,
        }
        for doc in documents
    ]

    return {
        "documents": response,
        "total": len(response)
    }


@router.get("/download/{document_id}")
def download_document(
    document_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    result = document_service.download_document(db, document_id)
    if result[0] is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    file_content, filename, mime_type = result
    
    return StreamingResponse(
        io.BytesIO(file_content),
        media_type=mime_type,
        headers={"Content-Disposition": f"attachment; filename={filename}"}
    )
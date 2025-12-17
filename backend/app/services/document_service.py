from sqlalchemy.orm import Session
from app.models.document import Document
from app.models.user import User
from app.services.storage_service import storage_service
from app.utils.encryption import encryption_service
from typing import List

class DocumentService:
    @staticmethod
    def create_document(
        db: Session,
        file_content: bytes,
        original_filename: str,
        document_type: str,
        file_size: int,
        mime_type: str,
        uploaded_by_id: int,
        patient_id: int
    ) -> Document:
        encrypted_filename, blob_url = storage_service.upload_file(
            file_content, original_filename, mime_type
        )
        
        document = Document(
            original_filename=original_filename,
            encrypted_filename=encrypted_filename,
            document_type=document_type,
            file_size=file_size,
            mime_type=mime_type,
            uploaded_by_id=uploaded_by_id,
            patient_id=patient_id,
            blob_url=blob_url
        )
        
        db.add(document)
        db.commit()
        db.refresh(document)
        return document
    
    @staticmethod
    def get_documents(db: Session, user_id: int, is_doctor: bool) -> List[Document]:
        if is_doctor:
            return db.query(Document).order_by(Document.created_at.desc()).all()
        else:
            return db.query(Document).filter(
                Document.patient_id == user_id
            ).order_by(Document.created_at.desc()).all()
    
    @staticmethod
    def get_document_by_id(db: Session, document_id: int) -> Document:
        return db.query(Document).filter(Document.id == document_id).first()
    
    @staticmethod
    def download_document(db: Session, document_id: int) -> tuple:
        document = DocumentService.get_document_by_id(db, document_id)
        if not document:
            return None, None
        
        file_content = storage_service.download_file(document.encrypted_filename)
        return file_content, document.original_filename, document.mime_type

document_service = DocumentService()
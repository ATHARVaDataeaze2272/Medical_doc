from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base

# class Document(Base):
#     __tablename__ = "documents"
    
#     id = Column(Integer, primary_key=True, index=True)
#     original_filename = Column(String(255), nullable=False)
#     encrypted_filename = Column(String(500), nullable=False, unique=True)
#     document_type = Column(String(50), nullable=False)
#     file_size = Column(Integer, nullable=False)
#     mime_type = Column(String(100), nullable=False)
    
#     uploaded_by_id = Column(Integer, ForeignKey("users.id"), nullable=False)
#     patient_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
#     blob_url = Column(String(1000), nullable=False)
    
#     created_at = Column(DateTime(timezone=True), server_default=func.now())
#     updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
#     uploaded_by = relationship("User", foreign_keys=[uploaded_by_id])
#     patient = relationship("User", foreign_keys=[patient_id])





# In app/models/document.py

class Document(Base):
    __tablename__ = "documents"
    
    id = Column(Integer, primary_key=True, index=True)
    original_filename = Column(String(255), nullable=False)
    encrypted_filename = Column(String(500), nullable=False, unique=True)
    document_type = Column(String(50), nullable=False)
    file_size = Column(Integer, nullable=False)
    mime_type = Column(String(100), nullable=False)
    
    uploaded_by_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    patient_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Now stores local path or future blob URL
    blob_url = Column(String(1000), nullable=False)
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    uploaded_by = relationship("User", foreign_keys=[uploaded_by_id])
    patient = relationship("User", foreign_keys=[patient_id])
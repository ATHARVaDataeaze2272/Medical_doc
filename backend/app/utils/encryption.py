from cryptography.fernet import Fernet
import base64
import uuid
from app.config import settings

class EncryptionService:
    def __init__(self):
        key = settings.ENCRYPTION_KEY.encode()
        self.cipher = Fernet(key)
    
    def encrypt_filename(self, original_filename: str) -> str:
        """Encrypt filename and return unique encrypted name"""
        unique_id = str(uuid.uuid4())
        combined = f"{unique_id}::{original_filename}"
        encrypted = self.cipher.encrypt(combined.encode())
        return base64.urlsafe_b64encode(encrypted).decode()
    
    def decrypt_filename(self, encrypted_filename: str) -> str:
        """Decrypt filename and return original name"""
        try:
            encrypted_bytes = base64.urlsafe_b64decode(encrypted_filename.encode())
            decrypted = self.cipher.decrypt(encrypted_bytes).decode()
            return decrypted.split("::", 1)[1]
        except:
            return "unknown_file"

encryption_service = EncryptionService()
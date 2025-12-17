# from azure.storage.blob import BlobServiceClient, ContentSettings
# from app.config import settings
# from app.utils.encryption import encryption_service


# class StorageService:
#     def __init__(self):
#         self.blob_service_client = None
#         self.container_name = None

#         # ✅ Blob storage disabled (DEV mode)
#         if not settings.ENABLE_BLOB:
#             print("ℹ️ Azure Blob Storage is disabled")
#             return

#         # ✅ Safety check
#         if not settings.AZURE_STORAGE_CONNECTION_STRING:
#             raise RuntimeError(
#                 "ENABLE_BLOB=true but AZURE_STORAGE_CONNECTION_STRING is missing"
#             )

#         if not settings.AZURE_STORAGE_CONTAINER_NAME:
#             raise RuntimeError(
#                 "ENABLE_BLOB=true but AZURE_STORAGE_CONTAINER_NAME is missing"
#             )

#         # ✅ Initialize only when enabled
#         self.blob_service_client = BlobServiceClient.from_connection_string(
#             settings.AZURE_STORAGE_CONNECTION_STRING
#         )
#         self.container_name = settings.AZURE_STORAGE_CONTAINER_NAME
#         self._ensure_container_exists()

#     def _ensure_container_exists(self):
#         try:
#             self.blob_service_client.create_container(self.container_name)
#         except Exception:
#             # Container already exists
#             pass

#     def _ensure_enabled(self):
#         if not self.blob_service_client:
#             raise RuntimeError("Azure Blob Storage is disabled")

#     def upload_file(self, file_content: bytes, original_filename: str, mime_type: str) -> tuple:
#         """Upload file to Azure Blob Storage and return encrypted filename and URL"""
#         self._ensure_enabled()

#         encrypted_filename = encryption_service.encrypt_filename(original_filename)

#         blob_client = self.blob_service_client.get_blob_client(
#             container=self.container_name,
#             blob=encrypted_filename
#         )

#         content_settings = ContentSettings(content_type=mime_type)

#         blob_client.upload_blob(
#             file_content,
#             overwrite=True,
#             content_settings=content_settings
#         )

#         return encrypted_filename, blob_client.url

#     def download_file(self, encrypted_filename: str) -> bytes:
#         """Download file from Azure Blob Storage"""
#         self._ensure_enabled()

#         blob_client = self.blob_service_client.get_blob_client(
#             container=self.container_name,
#             blob=encrypted_filename
#         )

#         return blob_client.download_blob().readall()

#     def delete_file(self, encrypted_filename: str) -> bool:
#         """Delete file from Azure Blob Storage"""
#         self._ensure_enabled()

#         try:
#             blob_client = self.blob_service_client.get_blob_client(
#                 container=self.container_name,
#                 blob=encrypted_filename
#             )
#             blob_client.delete_blob()
#             return True
#         except Exception:
#             return False


# # ✅ Safe singleton
# storage_service = StorageService()



import os
from app.config import settings
from app.utils.encryption import encryption_service


class StorageService:
    def __init__(self):
        self.upload_folder = settings.get_upload_folder()
        print(f"📁 Local storage enabled: {self.upload_folder}")

    def upload_file(self, file_content: bytes, original_filename: str, mime_type: str = None) -> tuple:
        """
        Saves file locally and returns:
        - encrypted_filename (used as key in DB)
        - full file path (stored as blob_url for consistency)
        """
        encrypted_filename = encryption_service.encrypt_filename(original_filename)
        file_path = os.path.join(self.upload_folder, encrypted_filename)

        with open(file_path, "wb") as f:
            f.write(file_content)

        # Return encrypted name and absolute path (or relative, depending on need)
        return encrypted_filename, file_path

    def download_file(self, encrypted_filename: str) -> bytes:
        file_path = os.path.join(self.upload_folder, encrypted_filename)
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        with open(file_path, "rb") as f:
            return f.read()

    def delete_file(self, encrypted_filename: str) -> bool:
        file_path = os.path.join(self.upload_folder, encrypted_filename)
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                return True
            return False
        except Exception:
            return False


# Singleton instance
storage_service = StorageService()
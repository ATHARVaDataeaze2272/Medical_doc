# from pydantic_settings import BaseSettings
# from typing import List, Optional


# class Settings(BaseSettings):
#     # Environment flags
#     ENABLE_DB: bool = False
#     ENABLE_BLOB: bool = False

#     # Database
#     DB_DRIVER: Optional[str] = None
#     DB_SERVER: Optional[str] = None
#     DB_PORT: Optional[int] = None
#     DB_NAME: Optional[str] = None
#     DB_USER: Optional[str] = None
#     DB_PASSWORD: Optional[str] = None

#     # Azure Storage
#     AZURE_STORAGE_CONNECTION_STRING: Optional[str] = None
#     AZURE_STORAGE_CONTAINER_NAME: Optional[str] = None

#     # Security
#     SECRET_KEY: str = "dev-secret"
#     ALGORITHM: str = "HS256"
#     ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

#     # Encryption
#     ENCRYPTION_KEY: str

#     # CORS
#     ALLOWED_ORIGINS: List[str] = ["http://localhost:5173"]

#     @property
#     def database_url(self) -> Optional[str]:
#         if not self.ENABLE_DB:
#             return None

#         return (
#             f"mssql+pyodbc://{self.DB_USER}:{self.DB_PASSWORD}"
#             f"@{self.DB_SERVER}:{self.DB_PORT}/{self.DB_NAME}"
#             f"?driver={self.DB_DRIVER.replace(' ', '+')}"
#         )

#     class Config:
#         env_file = ".env"
#         case_sensitive = True


# settings = Settings()




from pydantic_settings import BaseSettings
from typing import List, Optional
import os

class Settings(BaseSettings):
    # Environment flags
    ENABLE_DB: bool = True  # Now default to True for development
    ENABLE_BLOB: bool = False  # We disable blob, use local storage

    # Database - Support both PostgreSQL and SQL Server
    DATABASE_TYPE: str = "postgresql"  # "postgresql" or "mssql"

    # PostgreSQL settings
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "adj2272"
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    POSTGRES_DB: str = "medical_docs"

    # SQL Server settings (optional, only needed if DATABASE_TYPE=mssql)
    DB_DRIVER: Optional[str] = "ODBC Driver 18 for SQL Server"
    DB_SERVER: Optional[str] = None
    DB_PORT: Optional[int] = None
    DB_NAME: Optional[str] = None
    DB_USER: Optional[str] = None
    DB_PASSWORD: Optional[str] = None

    # Local storage path
    UPLOAD_FOLDER: str = "uploads"
    ALLOWED_ORIGINS: List[str] = ["http://localhost:5173", "http://localhost:3000"]

    # Security
    SECRET_KEY: str = "dev-secret-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # Encryption
    ENCRYPTION_KEY: str = "your-32-byte-base64-encoded-key-here=="  # Must be valid Fernet key

    @property
    def database_url(self) -> str:
        if not self.ENABLE_DB:
            raise RuntimeError("Database is disabled")

        if self.DATABASE_TYPE.lower() == "postgresql":
            return f"postgresql+psycopg2://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        elif self.DATABASE_TYPE.lower() == "mssql":
            if not all([self.DB_USER, self.DB_PASSWORD, self.DB_SERVER, self.DB_NAME]):
                raise RuntimeError("Missing SQL Server credentials")
            return (
                f"mssql+pyodbc://{self.DB_USER}:{self.DB_PASSWORD}"
                f"@{self.DB_SERVER}:{self.DB_PORT}/{self.DB_NAME}"
                f"?driver={self.DB_DRIVER.replace(' ', '+')}&TrustServerCertificate=yes"
            )
        else:
            raise ValueError("DATABASE_TYPE must be 'postgresql' or 'mssql'")

    def get_upload_folder(self) -> str:
        path = self.UPLOAD_FOLDER
        os.makedirs(path, exist_ok=True)
        return path

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
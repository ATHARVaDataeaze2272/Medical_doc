# from sqlalchemy import create_engine
# from sqlalchemy.ext.declarative import declarative_base
# from sqlalchemy.orm import sessionmaker
# from app.config import settings


# engine = None
# SessionLocal = None

# if settings.ENABLE_DB:
#     if not settings.database_url:
#         raise RuntimeError("ENABLE_DB=true but database configuration is missing")

#     engine = create_engine(
#         settings.database_url,
#         pool_pre_ping=True,
#         pool_recycle=3600,
#         echo=False
#     )

#     SessionLocal = sessionmaker(
#         autocommit=False,
#         autoflush=False,
#         bind=engine
#     )
# else:
#     print("ℹ️ Database is disabled")


# Base = declarative_base()


# def get_db():
#     if not SessionLocal:
#         raise RuntimeError("Database is disabled")

#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()




from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.config import settings

if not settings.ENABLE_DB:
    raise RuntimeError("Database is disabled in settings")

engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
    # For PostgreSQL, these are fine; for MSSQL, pyodbc handles it
    connect_args={} if "postgresql" in settings.database_url else {"TrustServerCertificate": "yes"}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from config import settings


engine=create_async_engine(settings.SQL_DB_URL)
# engine=create_async_engine("postgresql+asyncpg://postgres:04102005@localhost:5432/postgres")

session_factory=async_sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()
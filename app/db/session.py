from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings

password_file = Path(settings.database_password_file)
if password_file.is_file():
    database_password = password_file.read_text().strip()
else:
    database_password = settings.database_password

DATABASE_URL = (
    f"postgresql+psycopg://{settings.database_user}:{database_password}"
    f"@{settings.database_host}:{settings.database_port}/{settings.database_db}"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

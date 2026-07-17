from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from src.database.models import Base

# 项目根目录
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# data/database.db
DATABASE_PATH = PROJECT_ROOT / "data" / "database.db"

DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

# 创建数据库引擎
engine = create_engine(
    DATABASE_URL,
    echo=False,          # True 可以看到 SQL，开发时可打开
    future=True,
)

# 创建 Session
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)

def create_database():
    """创建所有数据表"""
    Base.metadata.create_all(bind=engine)
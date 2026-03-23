# PBL 模块数据库文件（共用项目总数据库，无独立连接）
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime

# 从项目总配置导入 全局数据库引擎
from config import engine, SessionLocal

# 项目统一 Base（所有模块共用）
Base = declarative_base()

# ===================== PBL 数据表 =====================
class PBLRecord(Base):
    __tablename__ = "pbl_records"
    
    id = Column(Integer, primary_key=True, index=True)
    grade_subject = Column(String(100), index=True)
    textbook_version = Column(String(100))
    unit = Column(String(200))
    difficulty = Column(String(20), default="综合型")
    teachingHours = Column(String(10), default="8")
    requirements = Column(Text, nullable=True)
    content = Column(Text, nullable=True)
    generated_content = Column(Text)
    created_at = Column(DateTime, default=datetime.now)

# 自动创建表（使用总项目引擎）
Base.metadata.create_all(bind=engine)

# ===================== 供路由使用的会话函数 =====================
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
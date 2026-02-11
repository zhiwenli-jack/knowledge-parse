"""数据模型定义"""
import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, Enum, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base


class SourceType(str, enum.Enum):
    """来源类型"""
    TEXT = "text"
    FILE = "file"
    URL = "url"


class TaskStatus(str, enum.Enum):
    """任务状态"""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class ParseTask(Base):
    """解析任务表"""
    __tablename__ = "parse_tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    source_type = Column(Enum(SourceType), nullable=False)
    source_content = Column(Text, nullable=False)
    raw_text = Column(Text, nullable=True)
    summary = Column(Text, nullable=True)
    status = Column(Enum(TaskStatus), default=TaskStatus.PENDING, nullable=False)
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    # 关系
    knowledge_points = relationship(
        "KnowledgePoint", back_populates="task", cascade="all, delete-orphan"
    )
    best_practices = relationship(
        "BestPractice", back_populates="task", cascade="all, delete-orphan"
    )


class KnowledgePoint(Base):
    """知识点表"""
    __tablename__ = "knowledge_points"

    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(Integer, ForeignKey("parse_tasks.id"), nullable=False)
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    importance = Column(Integer, default=3)
    category = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.now)

    # 关系
    task = relationship("ParseTask", back_populates="knowledge_points")


class BestPractice(Base):
    """最佳实践表"""
    __tablename__ = "best_practices"

    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(Integer, ForeignKey("parse_tasks.id"), nullable=False)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    scenario = Column(Text, nullable=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.now)

    # 关系
    task = relationship("ParseTask", back_populates="best_practices")

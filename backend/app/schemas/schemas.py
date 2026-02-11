"""Pydantic 请求/响应模型"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, HttpUrl


# ========== 请求模型 ==========

class ParseTextRequest(BaseModel):
    """文本解析请求"""
    title: str
    text: str


class ParseUrlRequest(BaseModel):
    """URL 解析请求"""
    title: str
    url: str


# ========== 响应模型 ==========

class KnowledgePointResponse(BaseModel):
    """知识点响应"""
    id: int
    task_id: int
    name: str
    description: str
    importance: int
    category: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class BestPracticeResponse(BaseModel):
    """最佳实践响应"""
    id: int
    task_id: int
    title: str
    content: str
    scenario: Optional[str] = None
    notes: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class TaskListResponse(BaseModel):
    """任务列表项响应（不含详细关联数据）"""
    id: int
    title: str
    source_type: str
    summary: Optional[str] = None
    status: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ParseTaskResponse(BaseModel):
    """任务详情响应（含知识点和最佳实践）"""
    id: int
    title: str
    source_type: str
    source_content: str
    raw_text: Optional[str] = None
    summary: Optional[str] = None
    status: str
    error_message: Optional[str] = None
    knowledge_points: list[KnowledgePointResponse] = []
    best_practices: list[BestPracticeResponse] = []
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

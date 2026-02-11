"""数据模式模块"""
from app.schemas.schemas import (
    ParseTextRequest,
    ParseUrlRequest,
    KnowledgePointResponse,
    BestPracticeResponse,
    TaskListResponse,
    ParseTaskResponse,
)

__all__ = [
    "ParseTextRequest",
    "ParseUrlRequest",
    "KnowledgePointResponse",
    "BestPracticeResponse",
    "TaskListResponse",
    "ParseTaskResponse",
]

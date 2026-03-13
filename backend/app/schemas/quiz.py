from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

from app.schemas.question import QuestionCreate, QuestionResponse


class QuizBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=200)
    description: str = Field(default="", max_length=1000)
    category: str = Field(default="General", max_length=50)
    thumbnail_url: Optional[str] = ""
    is_public: bool = True


class QuizCreate(QuizBase):
    questions: Optional[List[QuestionCreate]] = []


class QuizUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    thumbnail_url: Optional[str] = None
    is_public: Optional[bool] = None


class QuizResponse(QuizBase):
    id: int
    owner_id: int
    created_at: datetime
    updated_at: datetime
    questions_count: int = 0
    
    class Config:
        from_attributes = True


class QuizDetailResponse(QuizResponse):
    questions: List[QuestionResponse] = []


class QuizListResponse(BaseModel):
    quizzes: List[QuizResponse]
    total: int
    page: int
    page_size: int

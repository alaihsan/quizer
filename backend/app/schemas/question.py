from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class AnswerBase(BaseModel):
    answer_text: str = Field(..., min_length=1)
    is_correct: bool = False
    order: int
    image_url: Optional[str] = ""


class AnswerCreate(AnswerBase):
    pass


class AnswerResponse(AnswerBase):
    id: int
    question_id: int
    
    class Config:
        from_attributes = True


class QuestionBase(BaseModel):
    question_text: str = Field(..., min_length=1)
    question_type: str = "multiple_choice"
    time_limit: int = Field(default=30, ge=10, le=300)
    points: int = Field(default=100, ge=10)
    image_url: Optional[str] = ""
    order: int


class QuestionCreate(QuestionBase):
    answers: List[AnswerCreate]


class QuestionUpdate(BaseModel):
    question_text: Optional[str] = None
    question_type: Optional[str] = None
    time_limit: Optional[int] = None
    points: Optional[int] = None
    image_url: Optional[str] = None
    order: Optional[int] = None


class QuestionResponse(QuestionBase):
    id: int
    quiz_id: int
    created_at: datetime
    answers: List[AnswerResponse] = []
    
    class Config:
        from_attributes = True


class QuestionWithCorrectAnswer(QuestionResponse):
    correct_answer: Optional[AnswerResponse] = None

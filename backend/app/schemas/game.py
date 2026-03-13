from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class GameSessionBase(BaseModel):
    player_name: str = Field(..., min_length=2, max_length=50)


class GameSessionCreate(GameSessionBase):
    quiz_id: int
    join_code: Optional[str] = None


class GameSessionUpdate(BaseModel):
    status: Optional[str] = None
    current_question: Optional[int] = None
    score: Optional[int] = None
    streak: Optional[int] = None


class GameSessionResponse(BaseModel):
    id: int
    join_code: str
    quiz_id: int
    player_id: int
    player_name: str
    status: str
    current_question: int
    score: int
    streak: int
    created_at: datetime
    
    class Config:
        from_attributes = True


class GameSessionDetailResponse(GameSessionResponse):
    quiz_title: str
    total_questions: int


class LeaderboardEntry(BaseModel):
    id: int
    user_id: int
    username: str
    avatar_url: str
    score: int
    correct_answers: int
    total_questions: int
    accuracy: float
    completed_at: datetime
    
    class Config:
        from_attributes = True

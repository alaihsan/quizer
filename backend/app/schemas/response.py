from pydantic import BaseModel
from typing import Optional, Generic, TypeVar

T = TypeVar('T')


class ResponseModel(BaseModel, Generic[T]):
    success: bool = True
    message: str = "Success"
    data: Optional[T] = None


class ErrorResponse(BaseModel):
    success: bool = False
    message: str
    detail: Optional[str] = None

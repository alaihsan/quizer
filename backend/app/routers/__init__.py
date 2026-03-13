from .auth import router as auth_router
from .users import router as users_router
from .quizzes import router as quizzes_router

__all__ = ["auth_router", "users_router", "quizzes_router"]

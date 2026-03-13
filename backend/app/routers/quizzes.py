from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.database import get_db
from app.schemas import QuizCreate, QuizUpdate, QuizResponse, QuizDetailResponse, QuizListResponse
from app.models import Quiz, Question, Answer
from app.routers.auth import oauth2_scheme
from app.core.security import decode_access_token
from app.services import auth as auth_service

router = APIRouter(prefix="/quizzes", tags=["Quizzes"])


async def get_current_user_id(
    token: str = Depends(oauth2_scheme),
) -> int:
    """Get current user ID from token"""
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
        )
    return int(payload.get("sub", 0))


@router.get("", response_model=QuizListResponse)
async def list_quizzes(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=50),
    category: str | None = None,
    search: str | None = None,
    db: AsyncSession = Depends(get_db),
):
    """List all public quizzes"""
    query = select(Quiz).where(Quiz.is_public == True)
    
    if category:
        query = query.where(Quiz.category == category)
    if search:
        query = query.where(Quiz.title.ilike(f"%{search}%"))
    
    # Get total count
    count_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(count_query)
    total = total_result.scalar()
    
    # Get paginated results
    query = query.offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(query)
    quizzes = result.scalars().all()
    
    return QuizListResponse(
        quizzes=[QuizResponse.model_validate(q) for q in quizzes],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get("/my", response_model=QuizListResponse)
async def list_my_quizzes(
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """List current user's quizzes"""
    query = select(Quiz).where(Quiz.owner_id == user_id)
    result = await db.execute(query)
    quizzes = result.scalars().all()
    
    return QuizListResponse(
        quizzes=[QuizResponse.model_validate(q) for q in quizzes],
        total=len(quizzes),
        page=1,
        page_size=len(quizzes),
    )


@router.get("/{quiz_id}", response_model=QuizDetailResponse)
async def get_quiz(
    quiz_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Get quiz by ID with questions"""
    query = select(Quiz).where(Quiz.id == quiz_id)
    result = await db.execute(query)
    quiz = result.scalar_one_or_none()
    
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found",
        )
    
    return QuizDetailResponse.model_validate(quiz)


@router.post("", response_model=QuizResponse, status_code=status.HTTP_201_CREATED)
async def create_quiz(
    quiz_in: QuizCreate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Create new quiz"""
    quiz = Quiz(
        title=quiz_in.title,
        description=quiz_in.description,
        category=quiz_in.category,
        thumbnail_url=quiz_in.thumbnail_url,
        is_public=quiz_in.is_public,
        owner_id=user_id,
    )
    
    db.add(quiz)
    await db.flush()
    await db.refresh(quiz)
    
    # Add questions if provided
    if quiz_in.questions:
        for idx, q_in in enumerate(quiz_in.questions):
            question = Question(
                quiz_id=quiz.id,
                order=idx + 1,
                question_text=q_in.question_text,
                question_type=q_in.question_type,
                time_limit=q_in.time_limit,
                points=q_in.points,
                image_url=q_in.image_url,
            )
            db.add(question)
            await db.flush()
            await db.refresh(question)
            
            # Add answers
            for answer_in in q_in.answers:
                answer = Answer(
                    question_id=question.id,
                    answer_text=answer_in.answer_text,
                    is_correct=answer_in.is_correct,
                    order=answer_in.order,
                    image_url=answer_in.image_url,
                )
                db.add(answer)
    
    await db.commit()
    await db.refresh(quiz)
    
    return QuizResponse.model_validate(quiz)


@router.put("/{quiz_id}", response_model=QuizResponse)
async def update_quiz(
    quiz_id: int,
    quiz_in: QuizUpdate,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Update quiz"""
    query = select(Quiz).where(Quiz.id == quiz_id)
    result = await db.execute(query)
    quiz = result.scalar_one_or_none()
    
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found",
        )
    
    if quiz.owner_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this quiz",
        )
    
    update_data = quiz_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(quiz, field, value)
    
    await db.commit()
    await db.refresh(quiz)
    
    return QuizResponse.model_validate(quiz)


@router.delete("/{quiz_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_quiz(
    quiz_id: int,
    user_id: int = Depends(get_current_user_id),
    db: AsyncSession = Depends(get_db),
):
    """Delete quiz"""
    query = select(Quiz).where(Quiz.id == quiz_id)
    result = await db.execute(query)
    quiz = result.scalar_one_or_none()
    
    if not quiz:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Quiz not found",
        )
    
    if quiz.owner_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this quiz",
        )
    
    await db.delete(quiz)
    await db.commit()

from typing import List, Annotated

from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy import select, delete
from sqlalchemy.orm import Session

from database.models import Feedback as FeedbackModel, User as UserModel
from db_depends import get_db
from schemas.feedback import Feedback, FeedbackCreate

router = APIRouter(
    prefix='/feedback'
)


@router.get(
    path='/',
    response_model=List[Feedback]
)
async def feedbacks(db: Annotated[Session, Depends(get_db)]):
    stmt = select(FeedbackModel)
    result = list(db.scalars(stmt).all())
    return result


@router.get(
    path='/{feedback_id}',
    response_model=Feedback,
    status_code=status.HTTP_200_OK
)
async def feedback(
        feedback_id: int, db: Annotated[Session, Depends(get_db)]):
    stmt = select(FeedbackModel).where(FeedbackModel.id == feedback_id)
    result = db.scalars(stmt).first()
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail='Feedback not found')
    return result


@router.post(
    '/',
    response_model=Feedback,
    status_code=status.HTTP_201_CREATED
)
async def create_feedback(
        feedback: FeedbackCreate, db: Annotated[Session, Depends(get_db)]
) -> Feedback:
    stmt = select(UserWarning).where(UserModel.id == feedback.author_id)
    db_user = db.scalars(stmt).first()
    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail='User not found')
    db_feedback = FeedbackModel(**feedback.model_dump())
    db.add(db_feedback)
    db.commit()
    db.refresh(db_feedback)
    return db_feedback


@router.delete('/')
async def delete_feedback(
        feedback_id: int, db: Annotated[Session, Depends(get_db)]):
    stmt = delete(FeedbackModel).where(FeedbackModel.id == feedback_id)
    db.execute(stmt)
    return {'message': f'Feedback {feedback_id} deleted'}

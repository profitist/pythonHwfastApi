from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi import status
from sqlalchemy import select
from sqlalchemy.orm import Session

from database.models import User as UserModel
from db_depends import get_db
from schemas.feedback import Feedback
from schemas.user import User, UserCreate

router = APIRouter(prefix='/user')


@router.post(
    path='/', response_model=User, status_code=status.HTTP_201_CREATED
)
async def register(user: UserCreate, db: Annotated[Session, Depends(get_db)]):
    stmt = select(UserModel).where(UserModel.username == user.username)
    db_user = db.scalars(stmt).first()
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail='Username already exists'
        )
    user_to_add = UserModel(**user.model_dump())
    db.add(user_to_add)
    db.commit()
    db.refresh(user_to_add)
    return user_to_add


@router.get('/{feedback_id}')
async def get_feedback(feedback_id: int,
                       db: Annotated[Session, Depends(get_db)]):
    stmt = select(Feedback).where(Feedback.id == feedback_id)
    result = db.scalars(stmt).first()
    if result:
        return result
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail='Feedback not found'
    )

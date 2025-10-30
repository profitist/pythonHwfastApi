from sqlalchemy import String
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import ForeignKey
from database.database import BaseModel


class User(BaseModel):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(25), unique=True)
    reviews: Mapped['Review'] = relationship(
        'Review',
        back_populates='user'
    )


class Feedback(BaseModel):
    __tablename__ = 'feedback'

    id: Mapped[int] = mapped_column(primary_key=True)
    author_id: Mapped[int] = mapped_column(ForeignKey(User.id), unique=True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    text: Mapped[str] = mapped_column(String(500), nullable=False)

    user: Mapped['User'] = relationship(
        'User',
        back_populates='reviews'
    )

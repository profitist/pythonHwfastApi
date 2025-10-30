from pydantic import BaseModel, Field, ConfigDict


class FeedbackCreate(BaseModel):
    author_id: int = Field(..., gt=0)
    title: str = Field(..., min_length=1, max_length=100)
    text: str = Field(..., min_length=1, max_length=500)

    model_config = ConfigDict(from_attributes=True)


class Feedback(BaseModel):
    feedback_id: int = Field(..., gt=0)
    author_id: int = Field(..., gt=0)
    title: str = Field(..., min_length=1, max_length=100)
    text: str = Field(..., min_length=1, max_length=500)

    model_config = ConfigDict(from_attributes=True)

from pydantic import BaseModel, Field, ConfigDict


class User(BaseModel):
    id: int = Field(..., gt=0)
    username: str = Field(..., max_length=25, min_length=5)

    model_config = ConfigDict(from_attributes=True)


class UserCreate(BaseModel):
    username: str = Field(..., max_length=25, min_length=5)
    model_config = ConfigDict(from_attributes=True)

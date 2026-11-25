from pydantic import BaseModel


class UserBase(BaseModel):
    id: int
    name: str
    email: str


class User(UserBase):
    class Config:
        from_attributes = True
from pydantic import BaseModel, EmailStr, Field


class LoginIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


class RegisterIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    display_name: str = Field(min_length=2, max_length=120)


class UserOut(BaseModel):
    id: int
    email: EmailStr
    display_name: str
    role: str

    class Config:
        from_attributes = True


class MessageOut(BaseModel):
    detail: str

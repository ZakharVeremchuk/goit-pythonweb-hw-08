from pydantic import BaseModel, Field, EmailStr, ConfigDict, field_validator
from datetime import datetime
from typing import Optional


class ContactModel(BaseModel):
    name: str = Field(max_length=25)
    email: EmailStr
    phone: Optional[str] = None
    birthday: Optional[datetime] = None

    @field_validator('birthday', mode='before')
    @classmethod
    def make_naive(cls, v):
        if isinstance(v, datetime) and v.tzinfo is not None:
            return v.replace(tzinfo=None)
        return v


class ContactResponse(ContactModel):
    id: int

    model_config = ConfigDict(from_attributes=True)


class ContactUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=25)
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    birthday: Optional[datetime] = None

    @field_validator('birthday', mode='before')
    @classmethod
    def make_naive(cls, v):
        if isinstance(v, datetime) and v.tzinfo is not None:
            return v.replace(tzinfo=None)
        return v


class ContactStatusUpdate(BaseModel):
    done: bool

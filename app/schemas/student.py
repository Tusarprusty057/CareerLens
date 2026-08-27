from typing import Optional
from pydantic import BaseModel, EmailStr


class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    education_level: Optional[str] = None
    field_of_study: Optional[str] = None
    skills: list[str] = []
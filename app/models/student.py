from datetime import datetime
from typing import Optional


class Student:
    def __init__(
        self,
        name: str,
        email: str,
        education_level: Optional[str] = None,
        field_of_study: Optional[str] = None,
        skills: Optional[list[str]] = None,
    ):
        self.name = name
        self.email = email
        self.education_level = education_level
        self.field_of_study = field_of_study
        self.skills = skills or []
        self.created_at = datetime.utcnow()

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "education_level": self.education_level,
            "field_of_study": self.field_of_study,
            "skills": self.skills,
            "created_at": self.created_at,
        }
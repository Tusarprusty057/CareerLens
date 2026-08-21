from fastapi import APIRouter

from app.models.student import Student
from app.repositories.student_repository import StudentRepository
from app.schemas.student import StudentCreate

router = APIRouter(prefix="/students", tags=["Students"])


@router.post("/")
def create_student(student_data: StudentCreate):
    student = Student(
        name=student_data.name,
        email=student_data.email,
        education_level=student_data.education_level,
        field_of_study=student_data.field_of_study,
        skills=student_data.skills,
    )

    repository = StudentRepository()
    student_id = repository.create_student(student)

    return {
        "message": "Student created successfully",
        "student_id": student_id,
    }
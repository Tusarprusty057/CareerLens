from pymongo.errors import DuplicateKeyError

from app.auth.security import hash_password, verify_password
from app.models.student import Student
from app.models.user import User
from app.repositories.student_repository import StudentRepository
from app.repositories.user_repository import UserRepository


class AuthService:
    def __init__(self):
        self.users = UserRepository()
        self.students = StudentRepository()

    def register(
        self,
        name: str,
        email: str,
        password: str,
        education_level: str | None = None,
        field_of_study: str | None = None,
    ):
        email = email.lower().strip()

        if self.users.get_by_email(email):
            raise ValueError("An account with this email already exists.")

        password_hash = hash_password(password)

        user = User(
            email=email,
            password_hash=password_hash,
        )

        try:
            user_id = self.users.create_user(user)
        except DuplicateKeyError:
            raise ValueError("An account with this email already exists.")

        student = Student(
            name=name.strip(),
            email=email,
            education_level=education_level,
            field_of_study=field_of_study,
            skills=[],
        )

        try:
            student_id = self.students.create_student(student)
        except Exception:
            # Remove the user if profile creation fails so registration
            # does not leave an orphaned account.
            self.users.collection.delete_one({"_id": user_id})
            raise

        self.students.collection.update_one(
            {"_id": student_id},
            {"$set": {"user_id": user_id}},
        )

        return {
            "user_id": str(user_id),
            "student_id": str(student_id),
        }

    def authenticate(self, email: str, password: str):
        email = email.lower().strip()

        user = self.users.get_by_email(email)

        if not user:
            return None

        if not verify_password(password, user["password_hash"]):
            return None

        return user

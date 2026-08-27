from app.database import get_db
from app.models.student import Student


class StudentRepository:
    def __init__(self):
        self.db = get_db()
        self.collection = self.db["students"]

    def create_student(self, student: Student):
        result = self.collection.insert_one(student.to_dict())
        return str(result.inserted_id)
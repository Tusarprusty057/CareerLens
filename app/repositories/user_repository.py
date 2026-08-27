from pymongo.errors import DuplicateKeyError

from app.database import get_db
from app.models.user import User


class UserRepository:
    def __init__(self):
        self.db = get_db()
        self.collection = self.db["users"]

    def create_user(self, user: User):
        result = self.collection.insert_one(user.to_dict())
        return str(result.inserted_id)

    def get_by_email(self, email: str):
        return self.collection.find_one({
            "email": email.lower().strip()
        })

    def create_email_index(self):
        return self.collection.create_index(
            "email",
            unique=True,
        )

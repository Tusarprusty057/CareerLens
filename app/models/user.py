from datetime import datetime


class User:
    def __init__(
        self,
        email: str,
        password_hash: str,
    ):
        self.email = email.lower().strip()
        self.password_hash = password_hash
        self.created_at = datetime.utcnow()

    def to_dict(self):
        return {
            "email": self.email,
            "password_hash": self.password_hash,
            "created_at": self.created_at,
        }

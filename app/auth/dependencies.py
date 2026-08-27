from fastapi import Request
from fastapi.responses import RedirectResponse

from app.repositories.user_repository import UserRepository


def get_current_user(request: Request):
    user_id = request.session.get("user_id")

    if not user_id:
        return None

    try:
        from bson import ObjectId

        user = UserRepository().collection.find_one({
            "_id": ObjectId(user_id)
        })
    except Exception:
        return None

    return user


def require_current_user(request: Request):
    user = get_current_user(request)

    if not user:
        return RedirectResponse(
            url="/login",
            status_code=303,
        )

    return user

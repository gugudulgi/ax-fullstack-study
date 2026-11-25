from typing import List, Optional
from app.schemas.user import UserCreate, UserOut
from app.models.user import User


class UserService:
    def __init__(self):
        self._users: List[User] = [
            User(id=1, name="홍길동", email="hong@example.com"),
            User(id=2, name="김철수", email="kim@example.com"),
        ]
        self._next_id = 3

    def get_all_users(self) -> List[UserOut]:
        return [UserOut.model_validate(u) for u in self._users]

    def get_user_by_id(self, user_id: int) -> Optional[UserOut]:
        for u in self._users:
            if u.id == user_id:
                return UserOut.model_validate(u)
        return None

    def create_user(self, user_in: UserCreate) -> UserOut:
        new_user = User(id=self._next_id, name=user_in.name, email=user_in.email)
        self._users.append(new_user)
        self._next_id += 1
        return UserOut.model_validate(new_user)


user_service = UserService()
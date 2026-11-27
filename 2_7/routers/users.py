from fastapi import APIRouter, HTTPException

from schemas import UserIn, UserOut

router = APIRouter(prefix="/users", tags=["users"])
users_db: dict[int, dict] = {}

@router.post("", response_model=UserOut, status_code=201)
def create_user(user: UserIn):
    if any(u["email"] == user.email for u in users_db.values()):
        raise HTTPException(409, "이미 가입된 이메일입니다.")
    new_id = max(users_db, default=0) + 1
    users_db[new_id] = {"id": new_id, **user.model_dump()}
    
    return users_db[new_id]
from fastapi import Depends, Header, HTTPException
from config import API_KEYS

def pagination(page: int=1, size: int=10):
    return {"skip": (page-1) * size, "limit": size}

def get_current_user(x_api_key: str = Header(
        description="admin-key or user-key")):
    user = API_KEYS.get(x_api_key)
    return user


def admin_only(user: dict = Depends(get_current_user)):
    if user["role"] != "admin":
        raise HTTPException(403, "관리자만 가능합니다.")
    return user
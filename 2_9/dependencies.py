from fastapi import Depends, Header, HTTPException
from config import API_KEYS


def get_current_user(x_api_key: str = Header(
        description="librarian-key / member1-key / member2-key")):
    user = API_KEYS.get(x_api_key)
    if user is None:
        raise HTTPException(401, "유효하지 않은 API 키입니다.")
    return user


def librarian_only(user: dict = Depends(get_current_user)):
    if user["role"] != "librarian":
        raise HTTPException(403, "사서만 가능합니다.")
    return user


def member_only(user: dict = Depends(get_current_user)):
    if user["role"] != "member":
        raise HTTPException(403, "회원만 가능합니다.")
    return user

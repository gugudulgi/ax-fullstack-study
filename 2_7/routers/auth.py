from fastapi import APIRouter, Depends

from dependencies import admin_only, get_current_user, pagination

router = APIRouter(prefix="/auth", tags=["auth"])

@router.get("/me")
def me(user: dict = Depends(get_current_user)):
    return user

@router.get("/admin")
def admin_page(admin: dict=Depends(admin_only)):
    return {"msg": f"{admin["name"]}님, 관리자 페이지입니다."}

@router.get("/posts")
def my_posts(user: dict=Depends(get_current_user),
             p: dict=Depends(pagination)):
    return {"user": user["name"], "pagination": p}
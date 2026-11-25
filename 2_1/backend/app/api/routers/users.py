from fastapi import APIRouter, HTTPException, status
from app.schemas.user import User, UserCreate
from app.services.user_service import user_service

router = APIRouter()


@router.get("/", response_model=list[User])
def get_users():
    """사용자 목록 조회"""
    return user_service.get_all_users()


@router.get("/{user_id}", response_model=User)
def get_user(user_id: int):
    """사용자 상세 조회"""
    user = user_service.get_user_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="사용자를 찾을 수 없습니다.",
        )
    return user


@router.post("/", response_model=User, status_code=status.HTTP_201_CREATED)
def create_user(user_in: UserCreate):
    """사용자 생성"""
    return user_service.create_user(user_in)
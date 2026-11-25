from typing import Generator


def get_db() -> Generator:
    """DB 세션 의존성 (향후 DB 연동 시 사용)"""
    yield None
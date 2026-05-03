from typing import Any, Generic, Optional, TypeVar

from pydantic import BaseModel

T = TypeVar("T")


class StandardResponse(BaseModel, Generic[T]):
    success: bool = True
    message: str
    data: Optional[T] = None


def success_response(message: str, data: Any = None) -> dict:
    return StandardResponse(success=True, message=message, data=data).model_dump()


def error_response(message: str, data: Any = None) -> dict:
    return StandardResponse(success=False, message=message, data=data).model_dump()

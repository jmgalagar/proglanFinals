from dataclasses import dataclass
from typing import Generic, TypeVar, Optional

T = TypeVar("T")

@dataclass
class ApiResponse(Generic[T]):
    success: bool
    message: str
    data: Optional[T] = None

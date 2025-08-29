from typing import Optional

from ninja import Schema
from typing_extensions import TypeVar, Generic

T = TypeVar('T')


class StandardResponse(Schema, Generic[T]):
    data: Optional[T] = None
    message: str
    status: int = 200
    error: Optional[str] = None

class CreateResponse(StandardResponse):
    status: int = 201

class NotFoundResponse(StandardResponse):
    status: int = 404

class BadRequestResponse(StandardResponse):
    status: int = 400

class ExceptionResponse(StandardResponse):
    status: int = 500
    message: str = 'Server went wrong'


class Response(tuple, Generic[T]):
    """
    A tuple that represents an HTTP response with a status code and data.
    First parameter is the HTTP status code, second parameter is the response data.
    """
    def __new__(cls, data: StandardResponse[T]):
        return super().__new__(cls, (data.status, data))
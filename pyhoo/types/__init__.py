from typing import Any, Literal, TypedDict


class ErrorDescription(TypedDict):
    code: str
    description: str


class ApiResponse(TypedDict):
    result: list[dict[str, list[Any]]] | None
    error: ErrorDescription | None


Endpoint = Literal["chart", "fundamentals", "options"]

from typing import Any

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class AppError(Exception):
    """Base application error."""

    def __init__(
        self,
        message: str = "An unexpected error occurred",
        status_code: int = 500,
        detail: Any = None,
    ):
        self.message = message
        self.status_code = status_code
        self.detail = detail
        super().__init__(self.message)


class NotFoundError(AppError):
    """Resource not found."""

    def __init__(self, message: str = "Resource not found", detail: Any = None):
        super().__init__(message=message, status_code=404, detail=detail)


class ConflictError(AppError):
    """Resource conflict (e.g., duplicate)."""

    def __init__(self, message: str = "Resource already exists", detail: Any = None):
        super().__init__(message=message, status_code=409, detail=detail)


class ValidationError(AppError):
    """Input validation error."""

    def __init__(self, message: str = "Validation error", detail: Any = None):
        super().__init__(message=message, status_code=422, detail=detail)


class AuthenticationError(AppError):
    """Authentication failure."""

    def __init__(self, message: str = "Authentication failed", detail: Any = None):
        super().__init__(message=message, status_code=401, detail=detail)


class AuthorizationError(AppError):
    """Authorization failure."""

    def __init__(self, message: str = "Insufficient permissions", detail: Any = None):
        super().__init__(message=message, status_code=403, detail=detail)


class FileTooLargeError(AppError):
    """Uploaded file exceeds size limit."""

    def __init__(self, message: str = "File exceeds maximum allowed size", detail: Any = None):
        super().__init__(message=message, status_code=413, detail=detail)


class UnsupportedFileTypeError(AppError):
    """Uploaded file type not supported."""

    def __init__(self, message: str = "Unsupported file type", detail: Any = None):
        super().__init__(message=message, status_code=415, detail=detail)


def register_error_handlers(app: FastAPI) -> None:
    """Register global exception handlers on the FastAPI application."""

    @app.exception_handler(AppError)
    async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": {
                    "message": exc.message,
                    "detail": exc.detail,
                    "type": type(exc).__name__,
                }
            },
        )

    @app.exception_handler(Exception)
    async def unhandled_error_handler(request: Request, exc: Exception) -> JSONResponse:
        return JSONResponse(
            status_code=500,
            content={
                "error": {
                    "message": "Internal server error",
                    "detail": str(exc) if app.debug else None,
                    "type": "InternalServerError",
                }
            },
        )

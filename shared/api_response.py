# app/shared/api_response.py
from __future__ import annotations

from typing import Any, Optional
from fastapi.responses import JSONResponse

from shared.app_error import AppError


class ApiResponse:
    @staticmethod
    def success(message: str, data: Any = None, status: int = 200) -> JSONResponse:
        return JSONResponse(
            status_code=status,
            content={"success": True, "message": message, "data": data},
        )

    @staticmethod
    def error(
        error: Exception | Any, fallback_msg: Optional[str] = None
    ) -> JSONResponse:
        if isinstance(error, AppError):
            return JSONResponse(
                status_code=error.status,
                content={
                    "success": False,
                    "message": error.message,
                    "code": error.code,
                    "errors": error.details,
                },
            )

        # error desconocido
        err = AppError.internal(fallback_msg or "Error interno en el servidor")
        return JSONResponse(
            status_code=err.status,
            content={
                "success": False,
                "message": err.message,
                "code": err.code,
                "errors": None,
            },
        )

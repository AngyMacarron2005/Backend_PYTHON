# app/shared/app_error.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class AppError(Exception):
    message: str
    status: int = 500
    code: str = "INTERNAL_ERROR"
    details: Optional[Any] = None

    def __str__(self) -> str:
        return self.message

    @staticmethod
    def validation(message: str = "Datos inválidos", details: Any = None) -> "AppError":
        return AppError(message=message, status=400, code="VALIDATION_ERROR", details=details)

    @staticmethod
    def unauthorized(message: str = "No autorizado") -> "AppError":
        return AppError(message=message, status=401, code="UNAUTHORIZED")

    @staticmethod
    def forbidden(message: str = "Prohibido") -> "AppError":
        return AppError(message=message, status=403, code="FORBIDDEN")

    @staticmethod
    def not_found(message: str = "No encontrado") -> "AppError":
        return AppError(message=message, status=404, code="NOT_FOUND")

    @staticmethod
    def has_dependencies(message: str = "No se puede eliminar: tiene registros asociados") -> "AppError":
        return AppError(message=message, status=409, code="HAS_DEPENDENCIES")

    @staticmethod
    def conflict(message: str = "Conflicto") -> "AppError":
        return AppError(message=message, status=409, code="CONFLICT")

    @staticmethod
    def create_failed(message: str = "No se pudo crear el registro", details: Any = None) -> "AppError":
        return AppError(message=message, status=422, code="CREATE_FAILED", details=details)

    @staticmethod
    def dependency_invalid(message: str = "Relación inválida o inexistente") -> "AppError":
        return AppError(message=message, status=422, code="DEPENDENCY_INVALID")

    @staticmethod
    def internal(message: str = "Error interno en el servidor") -> "AppError":
        return AppError(message=message, status=500, code="INTERNAL_ERROR")
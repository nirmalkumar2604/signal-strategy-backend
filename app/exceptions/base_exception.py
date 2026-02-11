# app/exceptions/base_exception.py

class AppException(Exception):
    """
    Base exception for the application.
    Mirrors a RuntimeException / CustomBaseException in Java.
    """

    def __init__(
        self,
        message: str,
        code: str = "APP_ERROR",
        status_code: int = 400,
        details: dict | None = None,
    ):
        self.message = message
        self.code = code
        self.status_code = status_code
        self.details = details or {}

        super().__init__(message)

    def to_dict(self) -> dict:
        """
        Standardized error payload for API responses.
        """
        return {
            "error": {
                "code": self.code,
                "message": self.message,
                "details": self.details,
            }
        }
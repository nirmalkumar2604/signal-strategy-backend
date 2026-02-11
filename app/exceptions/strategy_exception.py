# app/exceptions/strategy_exception.py

class AppException(Exception):
    def __init__(
        self,
        message: str,
        status_code: int = 400,
        code: str = "APP_ERROR",
        details: dict | None = None,
    ):
        self.message = message
        self.status_code = status_code
        self.code = code
        self.details = details or {}
        super().__init__(message)


class StrategyAlreadyRunning(AppException):
    def __init__(self, strategy_id: str):
        super().__init__(
            message=f"Strategy '{strategy_id}' is already running",
            status_code=409,
            code="STRATEGY_ALREADY_RUNNING",
            details={"strategy_id": strategy_id},
        )


class StrategyNotFound(AppException):
    def __init__(self, strategy_id: str):
        super().__init__(
            message=f"Strategy '{strategy_id}' not found",
            status_code=404,
            code="STRATEGY_NOT_FOUND",
            details={"strategy_id": strategy_id},
        )
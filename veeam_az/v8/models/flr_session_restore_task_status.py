from enum import StrEnum


class FlrSessionRestoreTaskStatus(StrEnum):
    CANCELLED = "Cancelled"
    FAILED = "Failed"
    RUNNING = "Running"
    SUCCESS = "Success"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)

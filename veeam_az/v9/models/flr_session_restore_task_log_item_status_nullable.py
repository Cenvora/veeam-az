from enum import StrEnum


class FlrSessionRestoreTaskLogItemStatusNullable(StrEnum):
    CANCELLED = "Cancelled"
    ERROR = "Error"
    PENDING = "Pending"
    RUNNING = "Running"
    STARTING = "Starting"
    SUCCESS = "Success"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)

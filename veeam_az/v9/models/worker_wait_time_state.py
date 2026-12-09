from enum import StrEnum


class WorkerWaitTimeState(StrEnum):
    EXCEEDED = "Exceeded"
    OPTIMIZED = "Optimized"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class ValidationMessageSeverity(StrEnum):
    ERROR = "Error"
    UNKNOWN = "Unknown"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)

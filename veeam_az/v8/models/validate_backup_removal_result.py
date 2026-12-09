from enum import StrEnum


class ValidateBackupRemovalResult(StrEnum):
    ERROR = "Error"
    SUCCESS = "Success"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)

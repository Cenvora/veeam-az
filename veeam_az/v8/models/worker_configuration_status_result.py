from enum import StrEnum


class WorkerConfigurationStatusResult(StrEnum):
    FAILURE = "Failure"
    OK = "Ok"
    UNKNOWN = "Unknown"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)

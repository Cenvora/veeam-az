from enum import StrEnum


class RestorePointType(StrEnum):
    CONTINUOUS = "Continuous"
    FULL = "Full"
    INCREMENTAL = "Incremental"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

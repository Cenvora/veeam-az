from enum import StrEnum


class StorageAccountBottleneckState(StrEnum):
    NOISSUES = "NoIssues"
    THROTTLED = "Throttled"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

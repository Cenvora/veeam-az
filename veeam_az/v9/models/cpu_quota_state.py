from enum import StrEnum


class CpuQuotaState(StrEnum):
    EXCEEDED = "Exceeded"
    NOISSUES = "NoIssues"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

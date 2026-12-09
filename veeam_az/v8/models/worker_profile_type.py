from enum import StrEnum


class WorkerProfileType(StrEnum):
    ARCHIVE = "Archive"
    LARGE = "Large"
    MEDIUM = "Medium"
    SMALL = "Small"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

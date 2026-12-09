from enum import StrEnum


class DatabaseType(StrEnum):
    MANAGED = "Managed"
    UNKNOWN = "Unknown"
    UNMANAGED = "Unmanaged"

    def __str__(self) -> str:
        return str(self.value)

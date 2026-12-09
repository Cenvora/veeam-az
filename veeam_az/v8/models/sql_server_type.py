from enum import StrEnum


class SqlServerType(StrEnum):
    MANAGED = "Managed"
    UNKNOWN = "Unknown"
    UNMANAGED = "Unmanaged"

    def __str__(self) -> str:
        return str(self.value)

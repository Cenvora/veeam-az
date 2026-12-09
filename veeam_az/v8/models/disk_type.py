from enum import StrEnum


class DiskType(StrEnum):
    MANAGED = "Managed"
    UNKNOWN = "Unknown"
    UNMANAGED = "Unmanaged"

    def __str__(self) -> str:
        return str(self.value)

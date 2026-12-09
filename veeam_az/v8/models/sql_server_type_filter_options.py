from enum import StrEnum


class SqlServerTypeFilterOptions(StrEnum):
    ALL = "All"
    MANAGED = "Managed"
    UNMANAGED = "Unmanaged"

    def __str__(self) -> str:
        return str(self.value)

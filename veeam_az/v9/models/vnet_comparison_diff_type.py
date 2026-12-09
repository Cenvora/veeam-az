from enum import StrEnum


class VnetComparisonDiffType(StrEnum):
    ADDED = "Added"
    CHANGED = "Changed"
    DELETED = "Deleted"
    UNCHANGED = "Unchanged"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

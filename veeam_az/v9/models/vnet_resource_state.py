from enum import StrEnum


class VnetResourceState(StrEnum):
    CREATED = "Created"
    DELETED = "Deleted"
    MODIFIED = "Modified"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

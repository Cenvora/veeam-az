from enum import StrEnum


class BackupType(StrEnum):
    ALLSUBSCRIPTIONS = "AllSubscriptions"
    SELECTEDITEMS = "SelectedItems"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

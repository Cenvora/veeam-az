from enum import StrEnum


class VnetRestorePointRestoreType(StrEnum):
    SELECTEDITEMS = "SelectedItems"
    TODIFFERENT = "ToDifferent"
    TOORIGINAL = "ToOriginal"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

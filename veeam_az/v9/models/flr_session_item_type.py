from enum import StrEnum


class FlrSessionItemType(StrEnum):
    FILE = "File"
    FOLDER = "Folder"

    def __str__(self) -> str:
        return str(self.value)

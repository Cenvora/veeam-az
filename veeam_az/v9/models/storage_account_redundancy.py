from enum import StrEnum


class StorageAccountRedundancy(StrEnum):
    GRS = "GRS"
    GZRS = "GZRS"
    LRS = "LRS"
    RAGRS = "RAGRS"
    RAGZRS = "RAGZRS"
    UNKNOWN = "Unknown"
    ZRS = "ZRS"

    def __str__(self) -> str:
        return str(self.value)

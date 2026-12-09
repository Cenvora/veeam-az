from enum import StrEnum


class StorageTierNullable(StrEnum):
    ARCHIVE = "Archive"
    COLD = "Cold"
    COOL = "Cool"
    HOT = "Hot"
    INFERRED = "Inferred"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

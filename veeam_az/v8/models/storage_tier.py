from enum import StrEnum


class StorageTier(StrEnum):
    ARCHIVE = "Archive"
    COLD = "Cold"
    COOL = "Cool"
    HOT = "Hot"
    INFERRED = "Inferred"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

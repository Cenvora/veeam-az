from enum import StrEnum


class AzureStorageContainerSort(StrEnum):
    IMMUTABILITYENABLEDASC = "ImmutabilityEnabledAsc"
    IMMUTABILITYENABLEDDESC = "ImmutabilityEnabledDesc"
    NAMEASC = "NameAsc"
    NAMEDESC = "NameDesc"

    def __str__(self) -> str:
        return str(self.value)

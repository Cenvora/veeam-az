from enum import StrEnum


class AzureStorageFolderSort(StrEnum):
    NAMEASC = "NameAsc"
    NAMEDESC = "NameDesc"

    def __str__(self) -> str:
        return str(self.value)

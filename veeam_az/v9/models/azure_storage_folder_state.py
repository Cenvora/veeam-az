from enum import StrEnum


class AzureStorageFolderState(StrEnum):
    CONTAINSREPOSITORY = "ContainsRepository"
    EMPTY = "Empty"
    NOTEMPTY = "NotEmpty"
    NOTEXIST = "NotExist"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

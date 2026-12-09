from enum import StrEnum


class StorageAccountPublicAccess(StrEnum):
    DISABLED = "Disabled"
    DONOTMODIFY = "DoNotModify"
    ENABLED = "Enabled"

    def __str__(self) -> str:
        return str(self.value)

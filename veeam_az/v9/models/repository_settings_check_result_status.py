from enum import StrEnum


class RepositorySettingsCheckResultStatus(StrEnum):
    CONTAINERDOESNOTEXIST = "ContainerDoesNotExist"
    DOESNOTEXIST = "DoesNotExist"
    INCORRECTFORMAT = "IncorrectFormat"
    NOTREADY = "NotReady"
    STORAGEACCOUNTDOESNOTEXIST = "StorageAccountDoesNotExist"
    UNKNOWN = "Unknown"
    VALID = "Valid"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class RepositoryRestorePointState(StrEnum):
    CORRUPTED = "Corrupted"
    NOTAPPLICABLE = "NotApplicable"
    OK = "Ok"

    def __str__(self) -> str:
        return str(self.value)

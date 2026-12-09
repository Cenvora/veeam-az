from enum import StrEnum


class RepositoryOwnershipCheckResultStatus(StrEnum):
    HASANOTHEROWNER = "HasAnotherOwner"
    UNKNOWN = "Unknown"
    VALID = "Valid"

    def __str__(self) -> str:
        return str(self.value)

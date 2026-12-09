from enum import StrEnum


class ProtectionStatus(StrEnum):
    PROTECTED = "Protected"
    UNKNOWN = "Unknown"
    UNPROTECTED = "Unprotected"

    def __str__(self) -> str:
        return str(self.value)

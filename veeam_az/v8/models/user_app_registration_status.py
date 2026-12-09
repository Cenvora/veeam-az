from enum import StrEnum


class UserAppRegistrationStatus(StrEnum):
    ALLOWED = "Allowed"
    NOTALLOWED = "NotAllowed"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

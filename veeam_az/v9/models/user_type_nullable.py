from enum import StrEnum


class UserTypeNullable(StrEnum):
    IDENTITYPROVIDER = "IdentityProvider"
    INTERNAL = "Internal"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

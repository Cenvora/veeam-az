from enum import StrEnum


class ImmutabilityState(StrEnum):
    IMMUTABLE = "Immutable"
    MUTABLE = "Mutable"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

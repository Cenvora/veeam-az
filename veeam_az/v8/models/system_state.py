from enum import StrEnum


class SystemState(StrEnum):
    READY = "Ready"
    UNKNOWN = "Unknown"
    UPGRADING = "Upgrading"

    def __str__(self) -> str:
        return str(self.value)

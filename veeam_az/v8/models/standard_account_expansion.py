from enum import StrEnum


class StandardAccountExpansion(StrEnum):
    ALL = "All"
    NONE = "None"
    SERVERS = "Servers"

    def __str__(self) -> str:
        return str(self.value)

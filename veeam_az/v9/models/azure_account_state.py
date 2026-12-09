from enum import StrEnum


class AzureAccountState(StrEnum):
    CREATED = "Created"
    CREATING = "Creating"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

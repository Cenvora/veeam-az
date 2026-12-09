from enum import StrEnum


class DataRetrievalStatus(StrEnum):
    NONE = "None"
    RETRIEVED = "Retrieved"
    RETRIEVING = "Retrieving"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

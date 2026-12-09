from enum import StrEnum


class WorkerConfigurationExpansion(StrEnum):
    ALL = "All"
    NONE = "None"
    STATUS = "Status"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class RegionExpansion(StrEnum):
    ALL = "All"
    NONE = "None"
    SUBSCRIPTION = "Subscription"
    WORKERSUPPORT = "WorkerSupport"

    def __str__(self) -> str:
        return str(self.value)

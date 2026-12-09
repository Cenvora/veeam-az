from enum import StrEnum


class SlaComplianceStatusFilter(StrEnum):
    ALL = "All"
    METSLA = "MetSla"
    MISSEDSLA = "MissedSla"
    REMOVED = "Removed"

    def __str__(self) -> str:
        return str(self.value)

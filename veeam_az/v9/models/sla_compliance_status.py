from enum import StrEnum


class SlaComplianceStatus(StrEnum):
    METSLA = "MetSla"
    MISSEDSLA = "MissedSla"
    REMOVED = "Removed"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class ProtectionPolicySlaComplianceStatus(StrEnum):
    METSLA = "MetSla"
    MISSEDSLA = "MissedSla"
    NOTEXECUTED = "NotExecuted"

    def __str__(self) -> str:
        return str(self.value)

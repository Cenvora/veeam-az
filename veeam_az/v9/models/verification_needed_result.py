from enum import StrEnum


class VerificationNeededResult(StrEnum):
    NOTCONFIGUREDATALL = "NotConfiguredAtAll"
    UNKNOWN = "Unknown"
    VERIFICATIONNEEDED = "VerificationNeeded"

    def __str__(self) -> str:
        return str(self.value)

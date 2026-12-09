from enum import StrEnum


class LicenseType(StrEnum):
    EXTERNALVBR = "ExternalVbr"
    FREE = "Free"
    METEREDBILLING = "MeteredBilling"
    SUBSCRIPTION = "Subscription"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

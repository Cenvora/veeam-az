from enum import StrEnum


class LicensingServerStatus(StrEnum):
    AVAILABLE = "Available"
    NOTAVAILABLE = "NotAvailable"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

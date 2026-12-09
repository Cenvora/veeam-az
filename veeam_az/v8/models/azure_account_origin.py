from enum import StrEnum


class AzureAccountOrigin(StrEnum):
    DEVICE_AUTHENTICATION = "Device Authentication"
    IMPORTED_CERTIFICATE = "Imported Certificate"
    IMPORTED_SECRET = "Imported Secret"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

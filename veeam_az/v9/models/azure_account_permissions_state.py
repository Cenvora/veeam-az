from enum import StrEnum


class AzureAccountPermissionsState(StrEnum):
    ALLPERMISSIONSAVAILABLE = "AllPermissionsAvailable"
    MISSINGPERMISSIONS = "MissingPermissions"
    MISSINGSUBSCRIPTIONS = "MissingSubscriptions"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

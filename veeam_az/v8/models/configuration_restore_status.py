from enum import StrEnum


class ConfigurationRestoreStatus(StrEnum):
    CONFIGURATIONCHECK = "ConfigurationCheck"
    MAINTENANCEMODE = "MaintenanceMode"
    NEVEREXECUTED = "NeverExecuted"
    RESTORE = "Restore"

    def __str__(self) -> str:
        return str(self.value)

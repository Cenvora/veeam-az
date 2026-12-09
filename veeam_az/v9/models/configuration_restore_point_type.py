from enum import StrEnum


class ConfigurationRestorePointType(StrEnum):
    BYSCHEDULE = "BySchedule"
    MANUAL = "Manual"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

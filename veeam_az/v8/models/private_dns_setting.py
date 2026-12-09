from enum import StrEnum


class PrivateDnsSetting(StrEnum):
    DISABLED = "Disabled"
    MANAGEARECORDS = "ManageARecords"
    MANAGEAUTOMATICALLY = "ManageAutomatically"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class WorkerNetworkConfigurationType(StrEnum):
    AUTOMATIC = "Automatic"
    MANUAL = "Manual"

    def __str__(self) -> str:
        return str(self.value)

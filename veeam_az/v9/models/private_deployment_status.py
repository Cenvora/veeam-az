from enum import StrEnum


class PrivateDeploymentStatus(StrEnum):
    DISABLED = "Disabled"
    DISABLING = "Disabling"
    ENABLED = "Enabled"
    ENABLING = "Enabling"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class AzureEnvironmentNullable(StrEnum):
    CHINA = "China"
    GERMANY = "Germany"
    GLOBAL = "Global"
    UNKNOWN = "Unknown"
    USGOVERNMENT = "USGovernment"

    def __str__(self) -> str:
        return str(self.value)

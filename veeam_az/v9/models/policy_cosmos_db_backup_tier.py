from enum import StrEnum


class PolicyCosmosDbBackupTier(StrEnum):
    CONTINUOUS30DAYS = "Continuous30Days"
    CONTINUOUS7DAYS = "Continuous7Days"

    def __str__(self) -> str:
        return str(self.value)

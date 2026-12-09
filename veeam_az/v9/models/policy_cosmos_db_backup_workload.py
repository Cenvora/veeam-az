from enum import StrEnum


class PolicyCosmosDbBackupWorkload(StrEnum):
    MONGODB = "MongoDB"
    POSTGRESQL = "PostgreSQL"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class SqlPolicyBackupItemType(StrEnum):
    DATABASE = "Database"
    SQLSERVER = "SqlServer"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

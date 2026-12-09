from enum import StrEnum


class StandardAccountKind(StrEnum):
    DATABASE = "Database"
    SMTP = "Smtp"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

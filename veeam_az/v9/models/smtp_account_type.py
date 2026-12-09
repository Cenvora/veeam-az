from enum import StrEnum


class SmtpAccountType(StrEnum):
    BASIC = "Basic"
    NONE = "None"
    OAUTH2 = "OAuth2"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class OAuth2MailServiceKind(StrEnum):
    GOOGLE = "Google"
    MICROSOFT = "Microsoft"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

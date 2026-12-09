from enum import StrEnum


class RepositoryEncryptionMethod(StrEnum):
    KEYVAULT = "KeyVault"
    NONE = "None"
    PASSWORD = "Password"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

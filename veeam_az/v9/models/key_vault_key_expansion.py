from enum import StrEnum


class KeyVaultKeyExpansion(StrEnum):
    ALL = "All"
    NONE = "None"
    VERSIONS = "Versions"

    def __str__(self) -> str:
        return str(self.value)

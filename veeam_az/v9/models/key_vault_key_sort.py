from enum import StrEnum


class KeyVaultKeySort(StrEnum):
    NAMEASC = "NameAsc"
    NAMEDESC = "NameDesc"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class OAuth2AccountSort(StrEnum):
    NAMEASC = "NameAsc"
    NAMEDESC = "NameDesc"

    def __str__(self) -> str:
        return str(self.value)

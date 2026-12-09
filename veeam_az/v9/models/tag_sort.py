from enum import StrEnum


class TagSort(StrEnum):
    NAMEASC = "NameAsc"
    NAMEDESC = "NameDesc"
    VALUEASC = "ValueAsc"
    VALUEDESC = "ValueDesc"

    def __str__(self) -> str:
        return str(self.value)

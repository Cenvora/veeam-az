from enum import StrEnum


class PolicyExcludedItemsSort(StrEnum):
    NAMEASC = "NameAsc"
    NAMEDESC = "NameDesc"

    def __str__(self) -> str:
        return str(self.value)

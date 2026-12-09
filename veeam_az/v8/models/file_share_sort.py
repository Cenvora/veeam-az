from enum import StrEnum


class FileShareSort(StrEnum):
    ACCESSTIERASC = "AccessTierAsc"
    ACCESSTIERDESC = "AccessTierDesc"
    NAMEASC = "NameAsc"
    NAMEDESC = "NameDesc"
    REGIONASC = "RegionAsc"
    REGIONDESC = "RegionDesc"

    def __str__(self) -> str:
        return str(self.value)

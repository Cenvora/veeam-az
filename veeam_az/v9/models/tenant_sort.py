from enum import StrEnum


class TenantSort(StrEnum):
    NAMEASC = "NameAsc"
    NAMEDESC = "NameDesc"
    TENANTIDASC = "TenantIdAsc"
    TENANTIDDESC = "TenantIdDesc"

    def __str__(self) -> str:
        return str(self.value)

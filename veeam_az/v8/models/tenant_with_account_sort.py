from enum import StrEnum


class TenantWithAccountSort(StrEnum):
    ACCOUNTNAMEASC = "AccountNameAsc"
    ACCOUNTNAMEDESC = "AccountNameDesc"
    TENANTIDASC = "TenantIdAsc"
    TENANTIDDESC = "TenantIdDesc"
    TENANTNAMEASC = "TenantNameAsc"
    TENANTNAMEDESC = "TenantNameDesc"

    def __str__(self) -> str:
        return str(self.value)

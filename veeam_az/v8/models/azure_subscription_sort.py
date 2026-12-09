from enum import StrEnum


class AzureSubscriptionSort(StrEnum):
    AZUREACCOUNTEXPIRINGASC = "AzureAccountExpiringAsc"
    AZUREACCOUNTEXPIRINGDESC = "AzureAccountExpiringDesc"
    AZUREACCOUNTNAMEASC = "AzureAccountNameAsc"
    AZUREACCOUNTNAMEDESC = "AzureAccountNameDesc"
    IDASC = "IdAsc"
    IDDESC = "IdDesc"
    NAMEASC = "NameAsc"
    NAMEDESC = "NameDesc"
    STATUSASC = "StatusAsc"
    STATUSDESC = "StatusDesc"

    def __str__(self) -> str:
        return str(self.value)

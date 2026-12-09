from enum import StrEnum


class RepositoryExpansion(StrEnum):
    ALL = "All"
    AZUREACCOUNT = "AzureAccount"
    KEYVAULT = "KeyVault"
    NONE = "None"
    REGION = "Region"
    STORAGEACCOUNT = "StorageAccount"
    USEDSPACE = "UsedSpace"

    def __str__(self) -> str:
        return str(self.value)

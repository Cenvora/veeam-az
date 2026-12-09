from enum import StrEnum


class CosmosDbPolicyBackupItemType(StrEnum):
    ACCOUNT = "Account"
    RESOURCEGROUP = "ResourceGroup"
    SUBSCRIPTION = "Subscription"
    TAG = "Tag"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class NetworkSecurityGroupExpansion(StrEnum):
    ALL = "All"
    NONE = "None"
    RESOURCEGROUP = "ResourceGroup"
    SUBSCRIPTION = "Subscription"

    def __str__(self) -> str:
        return str(self.value)

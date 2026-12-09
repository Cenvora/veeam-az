from enum import StrEnum


class PolicyBackupItemType(StrEnum):
    REGION = "Region"
    RESOURCEGROUP = "ResourceGroup"
    SUBSCRIPTION = "Subscription"
    TAG = "Tag"
    UNKNOWN = "Unknown"
    VIRTUALMACHINE = "VirtualMachine"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class VirtualMachineExpansion(StrEnum):
    ACCOUNT = "Account"
    ALL = "All"
    NONE = "None"
    PROTECTIONSTATE = "ProtectionState"
    REGION = "Region"
    RESOURCEGROUP = "ResourceGroup"
    SUBSCRIPTION = "Subscription"

    def __str__(self) -> str:
        return str(self.value)

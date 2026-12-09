from enum import StrEnum


class VirtualNetworkExpansion(StrEnum):
    ALL = "All"
    NONE = "None"
    RESOURCEGROUP = "ResourceGroup"
    SUBNETS = "Subnets"

    def __str__(self) -> str:
        return str(self.value)

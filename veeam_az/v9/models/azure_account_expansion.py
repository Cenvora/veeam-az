from enum import StrEnum


class AzureAccountExpansion(StrEnum):
    ALL = "All"
    ASSIGNEDUSERS = "AssignedUsers"
    CLOUDSTATE = "CloudState"
    NONE = "None"
    TENANTS = "Tenants"

    def __str__(self) -> str:
        return str(self.value)

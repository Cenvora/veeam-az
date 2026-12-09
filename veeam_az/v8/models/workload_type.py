from enum import StrEnum


class WorkloadType(StrEnum):
    COSMOSDB = "CosmosDb"
    FILESHARES = "FileShares"
    SQL = "SQL"
    VIRTUALMACHINE = "VirtualMachine"
    VIRTUALNETWORK = "VirtualNetwork"
    WORKLOADINDEPENDENT = "WorkloadIndependent"

    def __str__(self) -> str:
        return str(self.value)

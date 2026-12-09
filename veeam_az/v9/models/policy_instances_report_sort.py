from enum import StrEnum


class PolicyInstancesReportSort(StrEnum):
    INSTANCENAMEASC = "InstanceNameAsc"
    INSTANCENAMEDESC = "InstanceNameDesc"
    JOBSTATUSASC = "JobStatusAsc"
    JOBSTATUSDESC = "JobStatusDesc"

    def __str__(self) -> str:
        return str(self.value)

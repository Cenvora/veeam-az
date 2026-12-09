from enum import StrEnum


class WorkerConfigurationSort(StrEnum):
    MAXINSTANCESASC = "MaxInstancesAsc"
    MAXINSTANCESDESC = "MaxInstancesDesc"
    MININSTANCESASC = "MinInstancesAsc"
    MININSTANCESDESC = "MinInstancesDesc"
    REGIONASC = "RegionAsc"
    REGIONDESC = "RegionDesc"
    STATUSASC = "StatusAsc"
    STATUSDESC = "StatusDesc"
    SUBNETASC = "SubnetAsc"
    SUBNETDESC = "SubnetDesc"

    def __str__(self) -> str:
        return str(self.value)

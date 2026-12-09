from enum import StrEnum


class WorkerProfileSort(StrEnum):
    MAXINSTANCESASC = "MaxInstancesAsc"
    MAXINSTANCESDESC = "MaxInstancesDesc"
    MININSTANCESASC = "MinInstancesAsc"
    MININSTANCESDESC = "MinInstancesDesc"
    REGIONASC = "RegionAsc"
    REGIONDESC = "RegionDesc"
    STATUSASC = "StatusAsc"
    STATUSDESC = "StatusDesc"

    def __str__(self) -> str:
        return str(self.value)

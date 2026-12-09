from enum import StrEnum


class CostEstimationFileShareSort(StrEnum):
    RESOURCENAMEASC = "ResourceNameAsc"
    RESOURCENAMEDESC = "ResourceNameDesc"
    SNAPSHOTCOSTASC = "SnapshotCostAsc"
    SNAPSHOTCOSTDESC = "SnapshotCostDesc"
    TOTALASC = "TotalAsc"
    TOTALDESC = "TotalDesc"

    def __str__(self) -> str:
        return str(self.value)

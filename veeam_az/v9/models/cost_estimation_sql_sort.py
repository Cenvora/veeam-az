from enum import StrEnum


class CostEstimationSqlSort(StrEnum):
    BACKUPCOSTASC = "BackupCostAsc"
    BACKUPCOSTDESC = "BackupCostDesc"
    RESOURCENAMEASC = "ResourceNameAsc"
    RESOURCENAMEDESC = "ResourceNameDesc"
    TOTALASC = "TotalAsc"
    TOTALDESC = "TotalDesc"
    TRAFFICCOSTASC = "TrafficCostAsc"
    TRAFFICCOSTDESC = "TrafficCostDesc"
    TRANSACTIONCOSTASC = "TransactionCostAsc"
    TRANSACTIONCOSTDESC = "TransactionCostDesc"

    def __str__(self) -> str:
        return str(self.value)

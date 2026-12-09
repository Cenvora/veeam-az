from enum import StrEnum


class CostEstimationWarningType(StrEnum):
    BACKUPTODIFFERENTREGION = "BackupToDifferentRegion"
    PRICEISAPPROXIMATE = "PriceIsApproximate"
    RETENTIONTOOSHORTFORCOOLSTORAGE = "RetentionTooShortForCoolStorage"
    SIMULATIONSHORTENED = "SimulationShortened"
    SNAPSHOTSRETENTIONAFFECTSCOSTS = "SnapshotsRetentionAffectsCosts"
    SNAPSHOTSRETENTIONAFFECTSTRAFFICCOSTS = "SnapshotsRetentionAffectsTrafficCosts"
    STAGINGSERVERINDIFFERENTREGIONTHANDATABASE = (
        "StagingServerInDifferentRegionThanDatabase"
    )
    STORAGECOULDBECHEAPER = "StorageCouldBeCheaper"
    UNKNOWN = "Unknown"
    VMHASNODISKS = "VmHasNoDisks"

    def __str__(self) -> str:
        return str(self.value)

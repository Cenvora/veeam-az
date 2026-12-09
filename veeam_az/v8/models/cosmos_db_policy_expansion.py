from enum import StrEnum


class CosmosDbPolicyExpansion(StrEnum):
    ALL = "All"
    EXCLUDEDRESOURCES = "ExcludedResources"
    LASTBACKUPSESSION = "LastBackupSession"
    LASTFINISHEDBACKUPSESSION = "LastFinishedBackupSession"
    NONE = "None"
    PROTECTEDRESOURCES = "ProtectedResources"
    REGIONS = "Regions"
    REPOSITORY = "Repository"
    TAGGROUPS = "TagGroups"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class VnetPolicyExpansion(StrEnum):
    ALL = "All"
    LASTBACKUPCOPYSESSION = "LastBackupCopySession"
    LASTBACKUPSESSION = "LastBackupSession"
    NONE = "None"
    TARGETREPOSITORY = "TargetRepository"

    def __str__(self) -> str:
        return str(self.value)

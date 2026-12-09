from enum import StrEnum


class FileShareBackupDestination(StrEnum):
    IMPORTEDSNAPSHOT = "ImportedSnapshot"
    MANUALSNAPSHOT = "ManualSnapshot"
    SNAPSHOT = "Snapshot"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class FileShareBackupDestinationFilterOptions(StrEnum):
    IMPORTEDSNAPSHOT = "ImportedSnapshot"
    MANUALSNAPSHOT = "ManualSnapshot"
    SNAPSHOT = "Snapshot"

    def __str__(self) -> str:
        return str(self.value)

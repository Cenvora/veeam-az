from enum import StrEnum


class ScheduleType(StrEnum):
    ARCHIVE = "Archive"
    BACKUP = "Backup"
    SNAPSHOT = "Snapshot"

    def __str__(self) -> str:
        return str(self.value)

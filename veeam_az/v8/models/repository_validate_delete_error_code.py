from enum import StrEnum


class RepositoryValidateDeleteErrorCode(StrEnum):
    HASACTIVEDATARETRIEVALTASK = "HasActiveDataRetrievalTask"
    UNKNOWN = "Unknown"
    USEDINCONFIGURATIONBACKUPSETTING = "UsedInConfigurationBackupSetting"

    def __str__(self) -> str:
        return str(self.value)

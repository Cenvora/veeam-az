from enum import StrEnum


class WorkerConfigurationCheckResultStatus(StrEnum):
    NETWORKDOESNOTEXIST = "NetworkDoesNotExist"
    VALID = "Valid"
    VALIDATIONERROR = "ValidationError"
    WORKERSUBSCRIPTIONCHANGED = "WorkerSubscriptionChanged"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class ErrorCode(StrEnum):
    CANNOTACCESSTENANTOFEDITEDSERVICEACCOUNT = (
        "CannotAccessTenantOfEditedServiceAccount"
    )

    def __str__(self) -> str:
        return str(self.value)

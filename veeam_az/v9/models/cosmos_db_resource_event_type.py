from enum import StrEnum


class CosmosDbResourceEventType(StrEnum):
    CREATE = "Create"
    DELETE = "Delete"
    RECREATE = "Recreate"
    REPLACE = "Replace"
    SYSTEMOPERATION = "SystemOperation"

    def __str__(self) -> str:
        return str(self.value)

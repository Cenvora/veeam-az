from enum import StrEnum


class CosmosDbCapacityMode(StrEnum):
    NONE = "None"
    PROVISIONED = "Provisioned"
    SERVERLESS = "Serverless"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

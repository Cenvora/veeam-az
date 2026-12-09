from enum import StrEnum


class MongoDbThroughputScalingType(StrEnum):
    AUTOSCALE = "Autoscale"
    MANUAL = "Manual"

    def __str__(self) -> str:
        return str(self.value)

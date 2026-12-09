from enum import StrEnum


class FlrSearchTaskState(StrEnum):
    NODATA = "NoData"
    PREPARING = "Preparing"
    READY = "Ready"

    def __str__(self) -> str:
        return str(self.value)

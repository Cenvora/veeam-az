from enum import StrEnum


class SlaFilterSessionStatus(StrEnum):
    ALL = "All"
    FAILURE = "Failure"
    SUCCESS = "Success"

    def __str__(self) -> str:
        return str(self.value)

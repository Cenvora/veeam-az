from enum import StrEnum


class FlrSessionRestoreType(StrEnum):
    KEEP = "Keep"
    OVERWRITE = "Overwrite"

    def __str__(self) -> str:
        return str(self.value)

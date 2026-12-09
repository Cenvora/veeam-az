from enum import StrEnum


class MonthMagnetType(StrEnum):
    FIRSTDAY = "FirstDay"
    LASTDAY = "LastDay"

    def __str__(self) -> str:
        return str(self.value)

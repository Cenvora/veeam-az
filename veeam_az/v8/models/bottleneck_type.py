from enum import StrEnum


class BottleneckType(StrEnum):
    CPU = "cpu"
    CPUCORELIMIT = "cpuCoreLimit"
    NOISSUES = "noIssues"
    RAM = "ram"

    def __str__(self) -> str:
        return str(self.value)

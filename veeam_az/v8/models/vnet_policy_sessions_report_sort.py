from enum import StrEnum


class VnetPolicySessionsReportSort(StrEnum):
    JOBSTATUSASC = "JobStatusAsc"
    JOBSTATUSDESC = "JobStatusDesc"
    TIMEASC = "TimeAsc"
    TIMEDESC = "TimeDesc"

    def __str__(self) -> str:
        return str(self.value)

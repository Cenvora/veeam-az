from enum import StrEnum


class PolicySessionsReportSort(StrEnum):
    JOBSTATUSASC = "JobStatusAsc"
    JOBSTATUSDESC = "JobStatusDesc"
    SESSIONTYPEASC = "SessionTypeAsc"
    SESSIONTYPEDESC = "SessionTypeDesc"
    TIMEASC = "TimeAsc"
    TIMEDESC = "TimeDesc"

    def __str__(self) -> str:
        return str(self.value)

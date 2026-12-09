from enum import StrEnum


class ContainerImmutabilityPolicyState(StrEnum):
    LOCKED = "Locked"
    NOTPRESENT = "NotPresent"
    UNLOCKED = "Unlocked"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class ContainerImmutabilityIssueReason(StrEnum):
    CONTAINERPOLICYNOTSET = "ContainerPolicyNotSet"
    UNKNOWN = "Unknown"
    UNSUPPORTEDBYAZURE = "UnsupportedByAzure"
    VERSIONINGFORBLOBSDISABLED = "VersioningForBlobsDisabled"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class CredentialsStateFilterOptions(StrEnum):
    ALL = "All"
    ONLYWITHCREDENTIALS = "OnlyWithCredentials"
    ONLYWITHOUTCREDENTIALS = "OnlyWithoutCredentials"

    def __str__(self) -> str:
        return str(self.value)

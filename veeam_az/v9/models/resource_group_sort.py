from enum import StrEnum


class ResourceGroupSort(StrEnum):
    IDASC = "IdAsc"
    IDDESC = "IdDesc"
    LOCATIONASC = "LocationAsc"
    LOCATIONDESC = "LocationDesc"
    NAMEASC = "NameAsc"
    NAMEDESC = "NameDesc"
    SUBSCRIPTIONNAMEASC = "SubscriptionNameAsc"
    SUBSCRIPTIONNAMEDESC = "SubscriptionNameDesc"

    def __str__(self) -> str:
        return str(self.value)

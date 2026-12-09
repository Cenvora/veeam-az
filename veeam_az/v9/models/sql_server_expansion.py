from enum import StrEnum


class SqlServerExpansion(StrEnum):
    ALL = "All"
    ELASTICPOOLS = "ElasticPools"
    NONE = "None"
    REGION = "Region"
    RESOURCEGROUP = "ResourceGroup"
    SUBSCRIPTION = "Subscription"
    TENANT = "Tenant"

    def __str__(self) -> str:
        return str(self.value)

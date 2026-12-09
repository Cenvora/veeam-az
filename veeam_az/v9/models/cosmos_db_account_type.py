from enum import StrEnum


class CosmosDbAccountType(StrEnum):
    GREMLIN = "Gremlin"
    MONGORU = "MongoRU"
    NOSQL = "NoSql"
    POSTGRESSQL = "PostgresSql"
    TABLE = "Table"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

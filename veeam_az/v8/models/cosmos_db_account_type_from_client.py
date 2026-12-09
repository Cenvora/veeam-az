from enum import StrEnum


class CosmosDbAccountTypeFromClient(StrEnum):
    GREMLIN = "Gremlin"
    MONGORU = "MongoRU"
    NOSQL = "NoSql"
    POSTGRESSQL = "PostgresSql"
    TABLE = "Table"

    def __str__(self) -> str:
        return str(self.value)

from enum import StrEnum


class StandardAccountSort(StrEnum):
    DESCRIPTIONASC = "DescriptionAsc"
    DESCRIPTIONDESC = "DescriptionDesc"
    NAMEASC = "NameAsc"
    NAMEDESC = "NameDesc"
    TYPEASC = "TypeAsc"
    TYPEDESC = "TypeDesc"
    USERNAMEASC = "UsernameAsc"
    USERNAMEDESC = "UsernameDesc"

    def __str__(self) -> str:
        return str(self.value)

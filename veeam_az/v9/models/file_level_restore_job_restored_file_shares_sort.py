from enum import StrEnum


class FileLevelRestoreJobRestoredFileSharesSort(StrEnum):
    FILEPATHASC = "FilePathAsc"
    FILEPATHDESC = "FilePathDesc"
    IDASC = "IdAsc"
    IDDESC = "IdDesc"
    NAMEASC = "NameAsc"
    NAMEDESC = "NameDesc"

    def __str__(self) -> str:
        return str(self.value)

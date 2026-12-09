from enum import StrEnum


class WorkerVmSizesSort(StrEnum):
    MEMORYASC = "MemoryAsc"
    MEMORYDESC = "MemoryDesc"
    NAMEASC = "NameAsc"
    NAMEDESC = "NameDesc"
    NUMBEROFCORESASC = "NumberOfCoresAsc"
    NUMBEROFCORESDESC = "NumberOfCoresDesc"

    def __str__(self) -> str:
        return str(self.value)

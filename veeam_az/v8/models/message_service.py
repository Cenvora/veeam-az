from enum import StrEnum


class MessageService(StrEnum):
    QUEUESTORAGE = "QueueStorage"
    SERVICEBUS = "ServiceBus"

    def __str__(self) -> str:
        return str(self.value)

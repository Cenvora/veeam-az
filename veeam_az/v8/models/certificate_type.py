from enum import StrEnum


class CertificateType(StrEnum):
    WEBSERVER = "WebServer"
    WORKER = "Worker"

    def __str__(self) -> str:
        return str(self.value)

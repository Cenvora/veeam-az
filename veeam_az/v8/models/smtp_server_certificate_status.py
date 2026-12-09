from enum import StrEnum


class SmtpServerCertificateStatus(StrEnum):
    ERROR = "Error"
    INSECUREUNVERIFIED = "InsecureUnverified"
    INSECUREVERIFIED = "InsecureVerified"
    SECUREVERIFIED = "SecureVerified"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)

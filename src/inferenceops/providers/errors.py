from typing import ClassVar


class ProviderError(Exception):
    retryable: ClassVar[bool] = False

    def __init__(self, provider: str, message: str, *, status_code: int | None = None) -> None:
        self.provider = provider
        self.status_code = status_code
        super().__init__(f"[{provider}] {message}")


class ProviderTimeoutError(ProviderError):
    """Gateway timeout, try another provider"""

    retryable = True


class ProviderUnavailableError(ProviderError):
    """5xx, connection refused; provider down, try another provider"""

    retryable = True


class ProviderRateLimitError(ProviderError):
    """429, provider throttling us try another"""

    retryable = True


class ProviderRequestError(ProviderError):
    """4xx, bad request, no need to retry"""

    retryable = False

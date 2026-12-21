import pytest

from inferenceops.providers.errors import (
    ProviderError,
    ProviderRateLimitError,
    ProviderRequestError,
    ProviderTimeoutError,
    ProviderUnavailableError,
)

ALL_ERRORS = [
    ProviderTimeoutError,
    ProviderUnavailableError,
    ProviderRateLimitError,
    ProviderRequestError,
]


@pytest.mark.parametrize(
    "error_class, expected_retryable",
    [
        (ProviderTimeoutError, True),
        (ProviderUnavailableError, True),
        (ProviderRateLimitError, True),
        (ProviderRequestError, False),
    ],
)
def test_retryable_for_subclass(error_class: type[ProviderError], expected_retryable: bool) -> None:
    assert error_class.retryable == expected_retryable


@pytest.mark.parametrize("error_class", ALL_ERRORS)
def test_subclass_is_instance_of_provider_error(error_class: type[ProviderError]) -> None:
    assert isinstance(error_class("x", "y"), ProviderError)


@pytest.mark.parametrize("error_class", ALL_ERRORS)
def test_std_error_stored_correctly(error_class: type[ProviderError]) -> None:

    err = error_class("openai-mini", "upstream returned 503", status_code=503)
    assert err.provider == "openai-mini"
    assert err.status_code == 503
    assert "openai-mini" in str(err)
    assert "upstream returned 503" in str(err)

    err2 = error_class("openai-mini", "upstream returned 503")
    assert err2.status_code is None


def test_base_class_catches_sub_class() -> None:
    with pytest.raises(ProviderError):
        raise ProviderTimeoutError("openai-mini", "connection timed out")

import pytest

from app.compliance import find_banned_terms, is_compliant


@pytest.mark.parametrize("text", ["Buy this asset", "SELL immediately", "Strong buy", "Target price is 100", "Expected return is positive", "A guaranteed rise", "Trade opportunity", "You should invest today", "Portfolio recommendation"])
def test_banned_advisory_language_is_detected(text: str) -> None:
    assert find_banned_terms(text)
    assert not is_compliant(text)


def test_safe_descriptive_language_passes() -> None:
    text = "Potentially affected assets are shown with a confidence level. This is not investment advice."
    assert find_banned_terms(text) == []
    assert is_compliant(text)

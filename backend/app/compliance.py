import re

BANNED_PATTERNS = {
    "buy": re.compile(r"\bbuy\b", re.IGNORECASE),
    "sell": re.compile(r"\bsell\b", re.IGNORECASE),
    "hold": re.compile(r"\bhold\b", re.IGNORECASE),
    "strong buy": re.compile(r"\bstrong\s+buy\b", re.IGNORECASE),
    "target price": re.compile(r"\btarget\s+price\b", re.IGNORECASE),
    "expected return": re.compile(r"\bexpected\s+return\b", re.IGNORECASE),
    "guaranteed movement": re.compile(r"\bguaranteed\s+(?:rise|fall)\b", re.IGNORECASE),
    "trade opportunity": re.compile(r"\btrade\s+opportunity\b", re.IGNORECASE),
    "investment instruction": re.compile(r"\byou\s+should\s+invest\b", re.IGNORECASE),
    "portfolio recommendation": re.compile(r"\bportfolio\s+recommendation\b", re.IGNORECASE),
}


def find_banned_terms(text: str) -> list[str]:
    """Return the policy labels matched in text, in deterministic order."""
    return [label for label, pattern in BANNED_PATTERNS.items() if pattern.search(text)]


def is_compliant(text: str) -> bool:
    return not find_banned_terms(text)

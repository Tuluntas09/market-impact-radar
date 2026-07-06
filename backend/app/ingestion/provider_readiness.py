from ..db import utc_now
from .provider_registry import list_providers


def provider_readiness() -> dict[str, object]:
    providers = list_providers()
    executable = [provider.provider_name for provider in providers if provider.execution_allowed]
    blocked = [provider.provider_name for provider in providers if not provider.execution_allowed]
    return {
        "generated_at": utc_now(),
        "total_providers": len(providers),
        "executable_providers": executable,
        "blocked_providers": blocked,
        "requires_terms_review_count": sum(provider.requires_license_review for provider in providers),
        "requires_credentials_count": sum(provider.requires_api_key for provider in providers),
        "next_step": "Review licensing, attribution, redistribution, retention, and credential requirements before enabling any external provider.",
    }

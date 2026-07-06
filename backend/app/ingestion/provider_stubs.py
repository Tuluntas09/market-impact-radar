from .models import RawProviderItem


class ProviderDisabledError(RuntimeError):
    """Raised when a disabled provider stub is invoked directly."""


class DisabledProviderStub:
    provider_name = "disabled_stub"
    source_type = "external_provider_stub"
    provenance_status = "unknown"
    license_note = "Provider integration is not authorized or configured."

    def fetch_items(self) -> list[RawProviderItem]:
        raise ProviderDisabledError(f"{self.provider_name} execution is disabled pending authorization and implementation.")


class KapProviderStub(DisabledProviderStub):
    provider_name = "kap_stub"


class AlphaVantageProviderStub(DisabledProviderStub):
    provider_name = "alpha_vantage_stub"


class FinnhubProviderStub(DisabledProviderStub):
    provider_name = "finnhub_stub"

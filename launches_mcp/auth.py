"""The one place the launches client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import Api

# The Launch Library 2 feed is a public document: the anonymous tier needs no
# outbound authentication (15 calls/hour; an optional token is the operator's
# to configure, never source's). Auth scheme, TLS profile, delegation, retries
# and credential rotation are SDK components.
_http = client_factory(
    url_env="LAUNCHES_BASE_URL",
    auth=NoAuth(),
    tls="launches",
    delegation=False,
)


def get_client() -> Api:
    """Return the launches client over the SDK-governed HTTP client."""
    return Api(_http())

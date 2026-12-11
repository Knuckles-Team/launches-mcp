"""The Launch Library 2 operations. The SDK serves one MCP tool per public method.

The Space Devs' Launch Library 2 (ll.thespacedevs.com, v2.3) catalogs launch
events: one document read per list operation, bounded by a `limit` and a
`mode`, the shape the fleet's own reader uses. The upcoming list runs soonest
first; the previous (latest) list runs most recent first. The feed is a public
document — read-only, no token for the anonymous tier (15 calls/hour), no
write path. Each launch stays a source record: the declared source maps it
onto the medulla geospatial-v1 :SpaceLaunchEvent class through its
`ontology_class` hint (CONN-LAUNCHES-MCP-R002), and the `net` the source
states materializes as `occurredAt` at certification time — never as a
declared field. The connector never redeclares a domain class.

The catalog's detailed documents may carry crew listings; the connector
declares no field over them and never maps a person (CONN-LAUNCHES-MCP-R004).
"""

from __future__ import annotations

from typing import Any

from scion_sdk.exceptions import RefusalError

#: The upcoming-launch list: soonest first (GEV's request shape: limit + mode).
UPCOMING_PATH = "/2.3.0/launches/upcoming/"
#: The previous-launch list: the latest launches, most recent first.
LATEST_PATH = "/2.3.0/launches/previous/"
#: The service's own page cap: a larger limit is refused, not silently cut.
MAX_LIMIT = 100
#: The request mode the fleet's reader uses for detailed launch documents.
MODE = "detailed"


def _check_limit(limit: int) -> None:
    """The limit guard: a whole number in 1..100, no fractions, no bools."""
    if isinstance(limit, bool) or not isinstance(limit, int):
        raise TypeError("limit must be a whole number of launches")
    if not 1 <= limit <= MAX_LIMIT:
        raise RefusalError("BAD_LIMIT", f"limit {limit} is outside [1, {MAX_LIMIT}]")


class Api:
    """One method per Launch Library 2 list operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def get_upcoming_launches(self, limit: int = 10) -> dict[str, Any]:
        """GET /2.3.0/launches/upcoming/: read the upcoming launch list, soonest first.

        `limit` is a whole number in 1..100 (the service's own page cap).
        Read-only: the feed is a public document.
        """
        return self._read(UPCOMING_PATH, limit)

    def get_latest_launches(self, limit: int = 10) -> dict[str, Any]:
        """GET /2.3.0/launches/previous/: read the latest launch list, most recent first.

        The same limit guard as the upcoming read. Read-only: the feed is a
        public document.
        """
        return self._read(LATEST_PATH, limit)

    def _read(self, path: str, limit: int) -> dict[str, Any]:
        _check_limit(limit)
        document = self._http.get(path, params={"mode": MODE, "limit": limit}).json()
        return {
            "count": document.get("count"),
            "results": document.get("results") or [],
        }

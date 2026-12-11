"""Tests of the launches client logic and its declarations. SDK behavior is tested by the SDK plugin."""

from __future__ import annotations

from pathlib import Path
from typing import Any
from unittest.mock import MagicMock

import pytest
from scion_sdk.exceptions import RefusalError

from launches_mcp.api_client import Api
from launches_mcp.connector_contracts import LOCATIONS
from launches_mcp.connector_sources import SOURCES

PKG = Path(__file__).resolve().parents[1] / "launches_mcp"

# One documented Launch Library 2 launch record (the shape both list modes
# return): the catalog's identity, name and the net it states.
_LAUNCH = {
    "id": "5591cfa3-6336-41ab-a37a-7c57aa28ab5f",
    "name": "Falcon 9 Block 5 | NROL-132",
    "net": "2026-12-05T21:00:00Z",
    "status": {"name": "Go"},
}


def _source_entries(sources: tuple[dict[str, Any], ...]) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    for declaration in sources:
        for value in declaration.values():
            if isinstance(value, list):
                entries.extend(entry for entry in value if isinstance(entry, dict))
    return entries


# spec: CONN-LAUNCHES-MCP-R001
@pytest.mark.spec("CONN-LAUNCHES-MCP-R001")
def test_the_upcoming_read_calls_the_list_endpoint() -> None:
    http = MagicMock()
    http.get.return_value.json.return_value = {"count": 1, "results": [_LAUNCH]}
    api = Api(http)

    document = api.get_upcoming_launches(limit=5)

    http.get.assert_called_once_with(
        "/2.3.0/launches/upcoming/", params={"mode": "detailed", "limit": 5}
    )
    assert document == {"count": 1, "results": [_LAUNCH]}


# spec: CONN-LAUNCHES-MCP-R001
@pytest.mark.spec("CONN-LAUNCHES-MCP-R001")
def test_the_latest_read_calls_the_previous_endpoint() -> None:
    http = MagicMock()
    http.get.return_value.json.return_value = {"count": 1, "results": [_LAUNCH]}
    api = Api(http)

    document = api.get_latest_launches(limit=5)

    http.get.assert_called_once_with(
        "/2.3.0/launches/previous/", params={"mode": "detailed", "limit": 5}
    )
    assert document == {"count": 1, "results": [_LAUNCH]}


# spec: CONN-LAUNCHES-MCP-R001
@pytest.mark.spec("CONN-LAUNCHES-MCP-R001")
@pytest.mark.parametrize(
    ("limit", "error", "reason"),
    [
        (0, RefusalError, "BAD_LIMIT"),
        (-1, RefusalError, "BAD_LIMIT"),
        (101, RefusalError, "BAD_LIMIT"),
        (2.5, TypeError, None),
    ],
)
def test_a_bad_limit_refuses(
    limit: object, error: type[Exception], reason: str | None
) -> None:
    http = MagicMock()
    api = Api(http)

    with pytest.raises(error) as caught:
        api.get_upcoming_launches(limit=limit)  # type: ignore[arg-type]
    if reason is not None:
        assert caught.value.reason == reason
    http.get.assert_not_called()


# spec: CONN-LAUNCHES-MCP-R002
@pytest.mark.spec("CONN-LAUNCHES-MCP-R002")
def test_the_declared_source_maps_onto_the_geospatial_launch_class() -> None:
    (entry,) = _source_entries(SOURCES)

    assert entry["source_id"] == "launches_ll2_upcoming"
    assert entry["record_type"] == "SpaceLaunchEvent"
    assert entry["records_path"] == "results"
    assert entry["id_field"] == "id"
    assert entry["title_field"] == "name"
    assert entry["tool"] == "launches_get_upcoming_launches"
    assert entry["mapping"]["ontology_class"] == "SpaceLaunchEvent"
    assert entry["mapping"]["fields"] == {}


# spec: CONN-LAUNCHES-MCP-R003
@pytest.mark.spec("CONN-LAUNCHES-MCP-R003")
def test_the_ontology_declares_only_sync_bookkeeping() -> None:
    body = (PKG / "ontology" / "launches.ttl").read_text(encoding="utf-8")

    assert ":LaunchesSyncRun a owl:Class" in body
    assert "rdfs:subClassOf core:Event" in body
    for domain_class in (
        ":SpaceLaunchEvent a",
        ":SpaceObject a",
        ":Person a",
    ):
        assert domain_class not in body, f"the connector redeclares {domain_class}"


# spec: CONN-LAUNCHES-MCP-R004
@pytest.mark.spec("CONN-LAUNCHES-MCP-R004")
def test_the_connector_never_tracks_a_person() -> None:
    for entry in _source_entries(SOURCES):
        assert "person" not in entry["record_type"].lower()
        assert "person" not in entry["mapping"]["ontology_class"].lower()
        # The source's detailed documents may carry crew listings; the
        # declaration maps none of them: no field names a person.
        for field in entry["mapping"]["fields"]:
            assert "person" not in field.lower()
            assert "crew" not in field.lower()
            assert "astronaut" not in field.lower()
    for location in LOCATIONS:
        assert all("person" not in held.lower() for held in location.holds)
    body = (PKG / "ontology" / "launches.ttl").read_text(encoding="utf-8")
    assert ":Person" not in body

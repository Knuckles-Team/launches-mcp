# Seam: launch event mapping

Provider: medulla MEDULLA-GEOSPATIAL-R001
Consumer: launches-mcp CONN-LAUNCHES-MCP-R002

## Wire shape

The declared source `launches_ll2_upcoming` sets `ontology_class` to `SpaceLaunchEvent`, `records_path` to `results`, `id_field` to `id` and `title_field` to `name`. It declares no fields. The `net` the source states becomes `occurredAt` at certification time. The connector never redeclares the class.

## Refusal codes

The connector adds no refusal code at this seam.

## Authoritative types

The geospatial-v1 `SpaceLaunchEvent` class in medulla. The `source_meta` helper in `scion_sdk.ingest.live_declaration`.

## Test vectors

`tests/test_api_client.py::test_the_declared_source_maps_onto_the_geospatial_launch_class`.

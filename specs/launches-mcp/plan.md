# CONN-LAUNCHES-MCP — Plan

## Architecture

`launches_mcp/api_client.py` holds one method per Launch Library 2 list
operation, with the limit guard and the fleet reader's request shape (`mode`
detailed plus `limit`). `launches_mcp/auth.py` builds the client from SDK
components (`NoAuth` — the anonymous tier is a public document). The SDK
`Connector` and `run` entry serve one tool per method, the prompts, skills,
ontology resources and the source declaration.

## Interfaces

Entry point `scion_sdk.connector`: `launches-mcp = "launches_mcp:connector"`.
Settings: `LAUNCHES_BASE_URL` (default `https://ll.thespacedevs.com`).
Tools: `launches_get_upcoming_launches`, `launches_get_latest_launches`.
Source: `launches_ll2_upcoming` → `SpaceLaunchEvent` (geospatial-v1).

## Reuse

Auth, TLS, delegation and retries: `scion_sdk.auth.client_factory`. Paging
and bounded extract: the SDK source lifecycle. The geospatial vocabulary and
its shapes: medulla geospatial-v1 (MEDULLA-GEOSPATIAL-R001/R002). The
adapter family convention: scion-sdk SCION-SOURCE-INGEST-R018/R018.1. The
family records (GeospatialFix and kin): scion-sdk `scion_sdk/geospatial/`.
The request shape and the terms wording follow the fleet's own reader (GEV
`spaceProviderRequests` / `DATA_SOURCES`).

## Decisions

- Two list reads, not a dispatch tool: the upcoming and latest lists are the
  feed's two public list operations; `limit` and `mode` are parameters of
  each (never a routing tool).
- The request shape follows the fleet's reader: `mode` detailed plus
  `limit`, on the LL2 list endpoints (`/2.3.0/launches/upcoming/` soonest
  first; `/2.3.0/launches/previous/` most recent first).
- The limit guard is the service's own page cap (1..100): a larger ask
  refuses rather than being silently cut.
- No declared fields: the `net` the source states materializes as
  `occurredAt` at certification time (mapping-contract rule 4); the source's
  edge is never a declared field.
- No token in source: `NoAuth` for the anonymous tier (15 calls/hour); the
  optional authenticated token is the operator's to configure, never source's.
- Bookkeeping-only ontology: the connector declares `LaunchesSyncRun`, never
  a second copy of `SpaceLaunchEvent` (the medulla mapping contract).
- No retention code.
- Crew listings are not mapped: the subject of every record is the launch
  event, never a natural person (mapping-contract rule 6).
- The payload, stage and recovery records are follow-on rows, not a second
  mapping inside this stream.

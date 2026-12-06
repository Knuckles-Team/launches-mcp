# CONN-LAUNCHES-MCP — Launches connector

Owner: launches-mcp.

## Outcome

The launches connector serves the Launch Library 2 catalog surface over MCP:
one read tool per public list operation, and one declared ingest source that
maps each launch onto the medulla geospatial-v1 `:SpaceLaunchEvent` class —
so launch events enter the world model through one vocabulary, with the `net`
the source states materializing as `occurredAt` at certification time, the
source's terms on the evidence spine, and no person as a subject anywhere in
the catalog.

## Caller chain

A caller reads the feed through the served tools
`launches_get_upcoming_launches` and `launches_get_latest_launches`
(`launches_mcp/api_client.py`); the SDK serves one tool per `Api` method and
the declared source (`launches_mcp/connector_sources.py`) through
`connector://resources`. Ingestion rides the SDK source lifecycle
(SCION-SOURCE-INGEST-R001: bounded extract, durable receipts, checkpoint
advance); the connector holds no retention code of its own.

## Cross-repo seams

- Binds the medulla contract
  `specs/geospatial-world-model/contracts/connector-geospatial-mapping.md`
  (MEDULLA-GEOSPATIAL-R001 vocabulary, MEDULLA-GEOSPATIAL-R002 shapes): the
  stream maps onto `:SpaceLaunchEvent` under rule 4 ("events happened at
  places"); it never re-declares a domain class, and it never maps a person
  (rule 6).
- Binds the scion-sdk contract `specs/scion-source-ingest/contracts/
  geospatial-live-feed.md` (SCION-SOURCE-INGEST-R018): the source
  declaration and the `ontology_class` hint follow the geospatial live-feed
  family convention.
- Source follow-ons (not this landing): the GEV source list also names the
  payload, stage and recovery records the catalog supplies for a launch;
  each lands as its own row here, never inside this stream's mapping.

## Scope

In scope: the feed operations, the source mapping, the prompts, skills and
ontology bookkeeping of the launches surface.
Out of scope: server start, tests of SDK behavior, version files, container
rendering and gates (the SDK and pipelines own them); the geospatial
vocabulary itself (medulla); retention enforcement (the engine); the
payload/stage/recovery follow-on sources; authenticated-tier token handling
(the operator's SDK credentials domain).

## Why a new spec

No spec in this repository owns the launches operations, and no connector
spec owns the Launch Library 2 surface. The geospatial vocabulary this
connector maps onto is owned by medulla (MEDULLA-GEOSPATIAL); the adapter
family convention is owned by scion-sdk (SCION-SOURCE-INGEST-R018). This
spec owns this connector's behavior against those contracts.

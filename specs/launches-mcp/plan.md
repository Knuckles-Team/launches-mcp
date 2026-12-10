# CONN-LAUNCHES-MCP — Plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).
Component: Connector
Code: ../../launches_mcp/api_client.py ../../launches_mcp/connector_sources.py ../../tests/

## Summary

The connector serves two read tools over the launch list feed and declares one ingest source that maps each launch onto `SpaceLaunchEvent`. A fleet agent reaches it through arbora. The runtime owner is `scion-sdk`, whose `Connector` and `client_factory` this package reuses.

## Technical Context

- **Language/Version**: Python 3.12–3.14
- **Primary Dependencies**: `scion-sdk`
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest over a mocked client; the SDK plugin covers SDK behavior
- **Target Platform**: Linux containers built by the pipelines images
- **Project Type**: connector (MCP server)
- **Performance Goals**: one list read per call, at most 100 launches
- **Constraints**: no credential; read-only; no retention code
- **Scale/Scope**: two tools, one source, one bookkeeping ontology

## Constitution Check

- One owner per concept: pass. The connector owns calls and mappings; medulla owns the vocabulary.
- Connectors depend on the SDK only: pass.
- No ratchets: pass. No row adds a suppression.

## Project Structure

```text
launches_mcp/__init__.py            existing  Connector declaration
launches_mcp/api_client.py          existing  list reads and limit guard
launches_mcp/auth.py                existing  client from SDK components
launches_mcp/connector_contracts.py existing  tool use, links, locations, roles
launches_mcp/connector_sources.py   existing  declared ingest source
launches_mcp/ontology/              existing  bookkeeping ontology
tests/test_api_client.py            existing  bound tests
```

## Phase 0: Research

No unknowns. [research.md](research.md) grounds each caller, contract and cross-repo row.

## Phase 1: Design

- **Owner:** launches-mcp owns every row; `scion-sdk` owns the runtime and ingest lifecycle.
- **Cohesion:** one method per list operation; the source declaration is data.
- **Dependency direction:** the package depends on `scion-sdk` only.
- **Interface depth:** None. The tools reuse the SDK `Connector` registration; no extra abstraction layer exists.
- **Special cases:** a limit outside 1..100 raises before any request.
- **State:** none.
- **Environment:** Python 3.12–3.14; the tests mock the HTTP client and open no socket.

## Phase 2: Task approach

`tasks.md` holds one task line per requirement row: the tools, the source, the ontology, then the ethics check.

## Complexity Tracking

None. No row adds a suppression, an exception or a second client.

## Build contract

The repository pre-commit hooks apply. The offline suite has no live-network dependency, and each row has a bound test that runs.

## Production caller chain

1. A fleet agent reaches the server through arbora over MCP.
2. The `Connector` in `launches_mcp/__init__.py` serves `Api.get_upcoming_launches` and `Api.get_latest_launches` as tools.
3. The SDK source lifecycle reads `SOURCES` and calls the upcoming tool for each sweep.

## Cross-repo seams

- `MEDULLA-GEOSPATIAL-R001`: the stream maps onto `SpaceLaunchEvent` ([contract](contracts/geospatial-event-mapping.md)).
- `SCION-SOURCE-INGEST-R018`: the source follows the live-feed convention ([contract](contracts/geospatial-live-feed.md)).

## Architecture

`launches_mcp/api_client.py` holds one method per Launch Library 2 list
operation, with the limit guard and the fleet reader's request shape (`mode`
detailed plus `limit`). `launches_mcp/auth.py` builds the client from SDK
components (`NoAuth` — the anonymous tier is a public document). The SDK
`Connector` and `run` entry serve one tool per method, the prompts, skills,
ontology resources and the source declaration.

## Interfaces

Entry point `scion_sdk.connector`: `launches-mcp = "launches_mcp:connector"`.
Settings: `LAUNCHES_BASE_URL`, read by the SDK client factory.
Tools: `launches_get_upcoming_launches`, `launches_get_latest_launches`.
Source: `launches_ll2_upcoming` → `SpaceLaunchEvent` (geospatial-v1).

## Reuse

Auth, TLS and delegation: `scion_sdk.auth.declare.client_factory`. Paging
and bounded extract: the SDK source lifecycle. The geospatial vocabulary and
its shapes: medulla geospatial-v1 (MEDULLA-GEOSPATIAL-R001/R002). The
adapter family convention: scion-sdk SCION-SOURCE-INGEST-R018. The request
shape and the terms wording follow the fleet's own reader.

## Decisions

- Two list reads, not a dispatch tool: the upcoming and latest lists are the
  feed's two public list operations; `limit` and `mode` are parameters of
  each (never a routing tool).
- The request shape follows the fleet's reader: `mode` detailed plus
  `limit`, on the LL2 list endpoints (`/2.3.0/launches/upcoming/` soonest
  first; `/2.3.0/launches/previous/` most recent first).
- The limit guard is the service's own page cap (1..100): a larger ask
  raises rather than being silently cut.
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

# launches-mcp

![PyPI - Version](https://img.shields.io/pypi/v/launches-mcp)
![PyPI - License](https://img.shields.io/pypi/l/launches-mcp)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/launches-mcp)

> MCP connector for the Launch Library 2 launch-event feed.

## Overview

The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

Each launch becomes one `SpaceLaunchEvent` fact of the medulla
geospatial-v1 vocabulary through the declared source mapping, with the `net`
the source states materializing as `occurredAt` at certification time — the
connector never redeclares a domain class, models launch events (never
people: crew listings are not part of the surface), and holds no retention
code of its own. See `specs/launches-mcp/`.

## Tools

The SDK serves one tool per `Api` method of `launches_mcp/api_client.py`, named `<prefix>_<method>`. Every tool is read-only.

| Tool | What it does |
|---|---|
| `launches_get_latest_launches` | GET /2.3.0/launches/previous/: read the latest launch list, most recent first. |
| `launches_get_upcoming_launches` | GET /2.3.0/launches/upcoming/: read the upcoming launch list, soonest first. |

## Data sources

Declared in `launches_mcp/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `launches_ll2_upcoming` | `launches_get_upcoming_launches` | `SpaceLaunchEvent` |

## Installation

```bash
pip install launches-mcp
launches-mcp --transport stdio
```

For HTTP, `launches-mcp --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind |
|---|---|
| `LAUNCHES_BASE_URL` | Endpoint |

`LAUNCHES_BASE_URL` — the Launch Library 2 base
(e.g. `https://ll.thespacedevs.com`). The feed is a public document: the
anonymous tier needs no token (15 calls/hour; an optional token is the
operator's to configure). The Space Devs' terms permit using and sharing the
data in any form, ask that it not be forwarded without added value, and
encourage — but do not require — attribution.

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/launches-mcp/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written.

## Development

```bash
uv sync --all-extras
uv run pytest
pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.

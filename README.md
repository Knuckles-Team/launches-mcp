# launches-mcp

MCP connector for the Launch Library 2 launch-event feed. The SDK serves
everything over MCP: tools, prompts, skills, ontology resources and the
data-source declaration (`connector://resources`).

    pip install launches-mcp
    launches-mcp --transport stdio

Settings: `LAUNCHES_BASE_URL` — the Launch Library 2 base
(e.g. `https://ll.thespacedevs.com`). The feed is a public document: the
anonymous tier needs no token (15 calls/hour; an optional token is the
operator's to configure). The Space Devs' terms permit using and sharing the
data in any form, ask that it not be forwarded without added value, and
encourage — but do not require — attribution.

Each launch becomes one `SpaceLaunchEvent` fact of the medulla
geospatial-v1 vocabulary through the declared source mapping, with the `net`
the source states materializing as `occurredAt` at certification time — the
connector never re-declares a domain class, models launch events (never
people: crew listings are not part of the surface), and holds no retention
code of its own. See `specs/launches-mcp/`.
